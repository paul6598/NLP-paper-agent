"""Validate evaluation files and source bindings; does not judge paper semantics."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


KINDS = {"analysis", "claim_link", "settings"}


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(root):
    import pymupdf

    errors, warnings, papers = [], [], []
    seen = set()

    def check(condition, message):
        if not condition:
            errors.append(message)

    def unique(value, label):
        check(isinstance(value, str) and bool(value), f"{label}: empty ID")
        check(value not in seen, f"{label}: duplicate ID {value}")
        seen.add(value)

    for path in sorted((root / "data").glob("*/metadata.json")):
        folder, meta = path.parent, read(path)
        paper = folder.name
        reference = read(folder / "inventory_reference.json")
        revised_path = folder / "evaluation_revised.jsonl"
        checks_path = revised_path if revised_path.is_file() else folder / "evaluation_draft.jsonl"
        rows = [json.loads(line) for line in checks_path.read_text().splitlines() if line.strip()]
        check(meta["paper_id"] == reference["paper_id"] == paper, f"{paper}: paper ID mismatch")
        check(meta["input_mode"] == "pdf_only_end_to_end", f"{paper}: input mode")
        check(meta["inventory_coverage_complete"] == reference["coverage_complete"], f"{paper}: coverage flags disagree")
        check(meta.get("pdf_sha256") == reference.get("pdf_sha256"), f"{paper}: reference PDF hash")
        source = Path(meta["local_pdf"]) if meta.get("local_pdf") else None
        if source and not source.is_absolute():
            source = root / source
        bound = bool(source and source.is_file() and meta.get("pdf_sha256"))
        pages = meta.get("pdf_page_count")
        if bound:
            check(sha(source) == meta["pdf_sha256"], f"{paper}: local PDF content changed")
            with pymupdf.open(source) as doc:
                if pages is not None:
                    check(pages == len(doc), f"{paper}: page count mismatch")
                pages = len(doc)
        else:
            warnings.append(f"{paper}: local PDF/SHA binding incomplete; scoring blocked")
        if "source_binding_ready" in meta:
            check(meta["source_binding_ready"] == bound, f"{paper}: source binding flag")
        if "source_binding_ready" in reference:
            check(reference["source_binding_ready"] == bound, f"{paper}: reference binding flag")

        def evidence(items, label):
            check(bool(items), f"{label}: missing evidence")
            for item in items:
                page = item.get("pdf_page")
                check(isinstance(page, int) and page >= 1 and (pages is None or page <= pages), f"{label}: invalid page {page}")
                check(bool(item.get("locator")), f"{label}: missing locator")

        experiments = reference["experiments"]
        ids = {exp["id"] for exp in experiments}
        if reference["coverage_complete"]:
            check(bool(ids), f"{paper}: complete reference is empty")
            check(not reference.get("unresolved_coverage"), f"{paper}: unresolved source coverage")
        else:
            warnings.append(f"{paper}: incomplete inventory; scoring blocked")
        for exp in experiments:
            unique(exp["id"], paper)
            for field in ("question", "varied_conditions", "evaluation_units", "protocol", "boundary_rule"):
                check(bool(exp.get(field)), f"{exp['id']}: missing {field}")
            evidence(exp["evidence"], exp["id"])
            if "annotation_basis" in exp:
                evidence(exp["annotation_basis"]["claim_evidence"], exp["id"] + " claim")
        for row in rows:
            rid = row["id"]
            unique(rid, paper)
            check(row["paper_id"] == paper, f"{rid}: paper ID")
            check(row["kind"] in KINDS, f"{rid}: unexpected kind")
            check(row["input_role"] == "grader_only", f"{rid}: gold input leakage")
            check(row["schema_version"] == "paper-check-v2", f"{rid}: schema")
            check("gold" not in row, f"{rid}: legacy gold field")
            mapped = set(row["experiment_ids"])
            check(bool(mapped) and mapped <= ids, f"{rid}: missing/unknown experiment mapping")
            check(row["mapping_status"] == "mapped", f"{rid}: mapping pending")
            check(bool(row["criteria"]), f"{rid}: no criteria")
            evidence(row["evidence"], rid)
            for criterion in row["criteria"]:
                unique(criterion["id"], rid)
                check(bool(criterion.get("required")), f"{rid}: empty criterion")
                check(criterion["score_values"] == [0, 1] and criterion["requires_evidence"] is True, f"{rid}: criterion rubric")
                if "experiment_ids" in criterion:
                    scope = set(criterion["experiment_ids"])
                    check(bool(scope) and scope <= mapped, f"{rid}: criterion scope exceeds check scope")
        exclusions_file = folder / "evaluation_exclusions.json"
        exclusions = read(exclusions_file) if checks_path == revised_path and exclusions_file.is_file() else {}
        for exp in experiments:
            for kind in KINDS:
                check(any(r["kind"] == kind and exp["id"] in r["experiment_ids"] for r in rows)
                      or kind in exclusions.get(exp["id"], {}), f"{exp['id']}: missing {kind}")
        audit_path = folder / "coverage_audit.json"
        if audit_path.exists():
            audit = read(audit_path)
            check(audit["source_pdf_sha256"] == meta["pdf_sha256"], f"{paper}: audit source hash")
            check(audit["source_page_count"] == pages, f"{paper}: audit page count")
            check(set(audit["checks_by_experiment"]) == ids, f"{paper}: audit inventory IDs")
            draft_rows = [json.loads(line) for line in (folder / "evaluation_draft.jsonl").read_text().splitlines() if line.strip()]
            for eid, kinds in audit["checks_by_experiment"].items():
                for kind, check_ids in kinds.items():
                    expected = {r["id"] for r in draft_rows if r["kind"] == kind and eid in r["experiment_ids"]}
                    check(set(check_ids) == expected, f"{paper}: stale audit mapping {eid}/{kind}")
            for item in audit["not_independent_experiments"]:
                evidence([item], paper + " exclusion")
        revised_count = None
        settings = None
        if checks_path == revised_path:
            card = read(folder / "scorecard.json")
            check(card.get("rubric_revision") == reference.get("rubric_revision", "2026-11-30"), f"{paper}: scorecard revision")
            check(card.get("checks_sha256") == sha(revised_path), f"{paper}: stale revised scorecard")
            check(card.get("inventory_sha256") == sha(folder / "inventory_reference.json"), f"{paper}: stale scorecard inventory")
            settings_path = folder / "settings_reference.json"
            settings = card.get("settings_reference")
            if settings_path.is_file():
                check(settings == read(settings_path) and card.get("settings_reference_sha256") == sha(settings_path),
                      f"{paper}: stale compiled settings")
            if settings:
                check(settings["schema_version"] == "reported-settings-v1"
                      and settings["paper_id"] == paper and settings["pdf_sha256"] == meta["pdf_sha256"]
                      and settings["inventory_sha256"] == card["inventory_sha256"], f"{paper}: settings source binding")
                check(settings["coverage_complete"] is True and set(settings["reviewed_pages"]) == set(range(1, pages + 1)),
                      f"{paper}: incomplete settings review")
                settings_coverage = set()
                for item in settings["settings"]:
                    unique(item["id"], paper)
                    check(all(isinstance(item[k], str) and item[k].strip() for k in ("name", "value", "applies_to"))
                          and isinstance(item["unit"], str), f"{item['id']}: invalid setting")
                    applies = set(item["experiment_ids"])
                    check(bool(applies) and applies <= ids, f"{item['id']}: settings applicability")
                    settings_coverage |= applies
                    evidence(item["evidence"], item["id"])
                check(settings_coverage | set(settings.get("no_reported_settings", {})) == ids,
                      f"{paper}: undocumented settings applicability")
            expected = {}
            for row in rows:
                if settings and row["kind"] == "settings":
                    continue
                label = row["id"]
                check(row["paper_id"] == paper and row["input_role"] == "grader_only", f"{label}: revised input binding")
                check(row["kind"] in KINDS and bool(row["criteria"]), f"{label}: revised criterion kind or list")
                for c in row["criteria"]:
                    cid = c["id"]
                    applies = set(c.get("experiment_ids", row["experiment_ids"]))
                    check(cid not in expected and bool(c["required"]), f"{cid}: duplicate or empty revised criterion")
                    check(bool(applies) and applies <= ids, f"{cid}: invalid revised scope")
                    check(c["score_values"] == [0, 1] and c["requires_evidence"] is True, f"{cid}: revised score rules")
                    loc = c.get("evidence", row["evidence"])
                    evidence(loc, cid)
                    for eid in applies:
                        expected.setdefault(cid, {})[eid] = (row["kind"], c["required"], loc)
            observed = {}
            check({e["id"] for e in card["experiments"]} == ids, f"{paper}: revised inventory IDs")
            active_exclusions = {eid: {kind: detail for kind, detail in omitted.items() if kind != "settings" or not settings}
                                 for eid, omitted in exclusions.items()}
            check({eid: details for eid, details in active_exclusions.items() if details}
                  == {e["id"]: e["not_scored"] for e in card["experiments"] if e.get("not_scored")},
                  f"{paper}: stale scorecard exclusions")
            for exp in card["experiments"]:
                missing = KINDS - ({'settings'} if settings else set()) - {c["kind"] for c in exp["criteria"]}
                omitted = exp.get("not_scored", {})
                check(missing == omitted.keys(), f"{exp['id']}: undocumented applicability")
                for detail in omitted.values():
                    check(bool(detail["reason"]), f"{exp['id']}: missing exclusion reason")
                    evidence(detail["evidence"], exp["id"])
                for c in exp["criteria"]:
                    observed.setdefault(c["id"], {})[exp["id"]] = (
                        c["kind"], c["pass_if"], c["reference_locations"])
            check(expected == observed, f"{paper}: compiled criteria, scopes or evidence differ")
            revised_count = len(expected)
        alignment_path = folder / "pilot_inventory_alignment.json"
        if alignment_path.exists():
            alignment = read(alignment_path)
            check(alignment["reference_sha256"] == sha(folder / "inventory_reference.json"), f"{paper}: stale pilot reference")
            prediction = root / alignment["prediction_path"]
            check(prediction.is_file() and alignment["prediction_sha256"] == sha(prediction), f"{paper}: stale pilot prediction")
            metrics = read(folder / "pilot_inventory_metrics.json")
            check(metrics["alignment_sha256"] == sha(alignment_path), f"{paper}: stale pilot alignment")
        if meta["annotation_status"] == "assistant_draft":
            check(meta.get("human_reviewer") is None, f"{paper}: draft marked as human-reviewed")
        papers.append({"paper_id": paper, "experiments": len(experiments), "checks": len(rows), "criteria": sum(len(r["criteria"]) for r in rows), "kinds": dict(Counter(r["kind"] for r in rows)), "source_bound": bound, "coverage_complete": reference["coverage_complete"], "annotation_status": meta["annotation_status"]})
        if revised_count is not None:
            papers[-1]["revised_criteria"] = revised_count
        if settings:
            papers[-1]["reported_settings"] = len(settings["settings"])
            papers[-1]["reported_setting_uses"] = sum(len(item["experiment_ids"]) for item in settings["settings"])
    return {"status": "pass" if not errors else "fail", "scope": "structure_source_binding_and_coverage_links_only_not_semantic_correctness", "papers": papers, "totals": {"papers": len(papers), **{key: sum(p[key] for p in papers) for key in ("experiments", "checks", "criteria")}, "revised_criteria": sum(p.get("revised_criteria", 0) for p in papers)}, "warnings": warnings, "errors": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = validate(args.root.resolve())
    if args.out:
        args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
