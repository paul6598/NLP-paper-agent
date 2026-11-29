"""Compatibility entry point for the archived judge_role module."""
from .archive import judge_role as _archived

main = _archived.main


def __getattr__(name):
    return getattr(_archived, name)


if __name__ == '__main__':
    main()
