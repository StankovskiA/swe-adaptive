# Instances pending a Python 3.15 rebuild

These are the manual, pre-automation instances. They are documented, but their target
Dockerfile is still 3.13 and they are excluded from the v2 counts.

- `SebRut_pygrocy` - pygrocy/grocy_api_client.py:795: in get_generic_objects_for_type
- `blue-oil_blueoil` - Expected: AttributeError: module 'configparser' has no attribute 'SafeConfigParser'
- `dstl_YAWNING-TITAN` - This benchmark assesses an agent's ability to update a Python project's dependencies and source code to support a newer 
- `interdotlink_ripe-updater` - ModuleNotFoundError: No module named 'pkg_resources'
- `iterative_mlem` - ModuleNotFoundError: No module named 'isort.deprecated'
- `jordaneremieff_djantic` - ModuleNotFoundError: No module named 'cgi'
- `litl_backoff` - Error 1 — `asyncio.get_event_loop()` raises RuntimeError in Python 3.10+ when called outside a running loop
- `lwinterface_panini` - aiohttp/_websocket.c:198:12: fatal error: longintrepr.h: No such file or directory
- `microsoft_mysqltoolsservice` - 2. **TypeError: 'bool' object is not callable** — tests in `query/` and `scripting/` that
- `multimeric_PandasSchema` - FAILED test/test_validation.py::Dtype::test_invalid_items - TypeError: Cannot interpret '<U7' as a data type
- `natelandau_obsidian-metadata` - `obsidian-metadata` is a CLI tool for managing Obsidian vault metadata. It pins `regex<2024.0.0,>=2023.8.8` as a core de
- `python-acoustics_python-acoustics` - E   ImportError: cannot import name 'sph_harm' from 'scipy.special'
- `python-consul_python-consul` - AttributeError: module 'pkgutil' has no attribute 'ImpImporter'
- `sassoftware_epdb` - ImportError while importing test module '/root/code/test/test_client.py'.
- `snok_drf-openapi-tester` - ModuleNotFoundError: No module named 'cgi'
- `socialpoint-labs_sqlbucket` - AttributeError: 'build_ext' object has no attribute 'cython_sources'
