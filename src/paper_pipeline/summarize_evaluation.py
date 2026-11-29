"""Compatibility entry point for the archived summarize_evaluation module."""
from .archive import summarize_evaluation as _archived

main = _archived.main


def __getattr__(name):
    return getattr(_archived, name)


if __name__ == '__main__':
    main()
