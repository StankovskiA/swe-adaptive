# Valid Case: jkwill87/stonky

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_api.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_api.py:1: in <module>
    from unittest import IsolatedAsyncioTestCase
E   ImportError: cannot import name 'IsolatedAsyncioTestCase' from 'unittest' (/usr/local/lib/python3.7/unittest/__init__.py)
=========================== short test summary info ============================
ERROR tests/test_api.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
=============================== 1 error in 0.22s ===============================
```

## Why 3.15 installation fails

```
#9 6.545   error: subprocess-exited-with-error
#9 6.545   
#9 6.545   × Building wheel for aiohttp (pyproject.toml) did not run successfully.
#9 6.545   │ exit code: 1
#9 6.545   ╰─> [200 lines of output]
#9 6.545       *********************
#9 6.545       * Accelerated build *
#9 6.545       *********************
#9 6.545       /tmp/pip-build-env-b7gn9663/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 6.545       !!
#9 6.545       
#9 6.545               ********************************************************************************
#9 6.545               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 6.545       
#9 6.545               License :: OSI Approved :: Apache Software License
#9 6.545       
#9 6.545               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 6.545               ********************************************************************************
#9 6.545       
#9 6.545       !!
```
