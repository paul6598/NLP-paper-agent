"""Compatibility entry point for the archived synthesize module."""
from .archive import synthesize as _archived

main = _archived.main


def __getattr__(name):
    return getattr(_archived, name)


if __name__ == '__main__':
    main()
