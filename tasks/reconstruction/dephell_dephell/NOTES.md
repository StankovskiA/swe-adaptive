# Valid Case: dephell/dephell

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
ImportError while loading conftest '/root/code/tests/conftest.py'.
tests/conftest.py:8: in <module>
    from aioresponses import aioresponses
/usr/local/lib/python3.7/site-packages/aioresponses/__init__.py:2: in <module>
    from .core import CallbackResult, aioresponses
/usr/local/lib/python3.7/site-packages/aioresponses/core.py:70: in <module>
    class RequestMatch(object):
/usr/local/lib/python3.7/site-packages/aioresponses/core.py:131: in RequestMatch
    def _build_raw_headers(self, headers: Mapping[str, str]) -> Tuple:
E   TypeError: 'ABCMeta' object is not subscriptable
```

## Why 3.15 installation fails

```
#9 14.89 Traceback (most recent call last):
#9 14.89   File "/usr/local/bin/pip", line 3, in <module>
#9 14.89     from pip._internal.main import main
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_internal/main.py", line 13, in <module>
#9 14.89     from pip._internal.cli.autocompletion import autocomplete
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/autocompletion.py", line 11, in <module>
#9 14.89     from pip._internal.cli.main_parser import create_main_parser
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/main_parser.py", line 7, in <module>
#9 14.89     from pip._internal.cli import cmdoptions
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/cmdoptions.py", line 25, in <module>
#9 14.89     from pip._internal.locations import USER_CACHE_DIR, get_src_prefix
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_internal/locations.py", line 18, in <module>
#9 14.89     from pip._internal.utils import appdirs
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_internal/utils/appdirs.py", line 16, in <module>
#9 14.89     from pip._internal.utils.compat import WINDOWS, expanduser
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_internal/utils/compat.py", line 17, in <module>
#9 14.89     from pip._vendor.urllib3.util import IS_PYOPENSSL
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_vendor/urllib3/__init__.py", line 7, in <module>
#9 14.89     from .connectionpool import HTTPConnectionPool, HTTPSConnectionPool, connection_from_url
#9 14.89   File "/usr/local/lib/python3.15/site-packages/pip/_vendor/urllib3/connectionpool.py", line 11, in <module>
```
