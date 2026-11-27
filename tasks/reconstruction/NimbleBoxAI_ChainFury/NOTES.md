# Valid Case: NimbleBoxAI/ChainFury

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
ImportError while importing test module '/root/code/tests/test_base_chain2.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.9/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_base_chain2.py:3: in <module>
    from chainfury import (
chainfury/__init__.py:17: in <module>
    from chainfury.base import (
chainfury/base.py:19: in <module>
    from tuneapi.utils import load_module_from_path, to_json, from_json
/usr/local/lib/python3.9/site-packages/tuneapi/utils/__init__.py:22: in <module>
    from tuneapi.utils.parallel import (
/usr/local/lib/python3.9/site-packages/tuneapi/utils/parallel.py:16: in <module>
    from tqdm import trange
E   ModuleNotFoundError: No module named 'tqdm'
__________________ ERROR collecting tests/test_base_types.py ___________________
ImportError while importing test module '/root/code/tests/test_base_types.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
```

## Why 3.15 installation fails

```
#9 2.957 ERROR: Package 'chainfury' requires a different Python: 3.15.0 not in '<3.12,>=3.9'
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -e .  && pip install pytest:
2.293   Installing build dependencies: started
2.567   Installing build dependencies: finished with status 'done'
2.568   Checking if build backend supports build_editable: started
2.723   Checking if build backend supports build_editable: finished with status 'done'
2.724   Getting requirements to build editable: started
2.803   Getting requirements to build editable: finished with status 'done'
2.804   Preparing editable metadata (pyproject.toml): started
2.951   Preparing editable metadata (pyproject.toml): finished with status 'done'
2.957 INFO: pip is looking at multiple versions of chainfury to determine which version is compatible with other requirements. This could take a while.
2.957 ERROR: Package 'chainfury' requires a different Python: 3.15.0 not in '<3.12,>=3.9'
------
_Dockerfile_tmp_NimbleBoxAI_ChainFury_28496:5
--------------------
   4 |     COPY . .
   5 | >>> RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip \
   6 | >>>  && pip install -e . \
```
