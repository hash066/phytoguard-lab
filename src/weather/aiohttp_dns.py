"""Work around Windows aiodns failing while system DNS works.

gcsfs/fsspec HTTP use aiohttp's AsyncResolver (aiodns). On this lab PC that
resolver raises ``Could not contact DNS servers`` even though urllib can
reach storage.googleapis.com. Patch both bound names before opening Zarr.
"""

from __future__ import annotations

_PATCHED = False


def patch_threaded_resolver() -> str:
    global _PATCHED
    try:
        import aiohttp.connector as connector
        import aiohttp.resolver as resolver
    except ImportError:
        return "aiohttp_not_installed"
    threaded = resolver.ThreadedResolver
    resolver.DefaultResolver = threaded
    connector.DefaultResolver = threaded
    _PATCHED = True
    return "threaded_resolver"
