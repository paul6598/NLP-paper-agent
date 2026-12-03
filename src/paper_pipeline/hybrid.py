"""Compatibility entry point for the archived hybrid module."""
from .archive import hybrid as _archived

main = _archived.main


def __getattr__(name):
    return getattr(_archived, name)


if __name__ == '__main__':
    main()
