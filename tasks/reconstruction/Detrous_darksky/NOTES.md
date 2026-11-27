# Valid Case: Detrous/darksky

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_forecast.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_forecast.py:9: in <module>
    import aioresponses
E   ModuleNotFoundError: No module named 'aioresponses'
=========================== short test summary info ============================
ERROR tests/test_forecast.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
=============================== 1 error in 0.15s ===============================
```

## Why 3.15 installation fails

```
#9 8.465   error: subprocess-exited-with-error
#9 8.465   
#9 8.465   × Building wheel for multidict (pyproject.toml) did not run successfully.
#9 8.465   │ exit code: 1
#9 8.465   ╰─> [123 lines of output]
#9 8.465       <string>:35: DeprecationWarning: codecs.open() is deprecated. Use open() instead.
#9 8.465       /tmp/pip-build-env-ki_bcukv/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 8.465       !!
#9 8.465       
#9 8.465               ********************************************************************************
#9 8.465               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 8.465       
#9 8.465               License :: OSI Approved :: Apache Software License
#9 8.465       
#9 8.465               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 8.465               ********************************************************************************
#9 8.465       
#9 8.465       !!
#9 8.465         self._finalize_license_expression()
#9 8.465       **********************
```
