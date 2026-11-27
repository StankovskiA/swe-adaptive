# Valid Case: iotaledger-archive/iota.py

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.10 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.10

unknown — check log output above for details

```
----------------------------------------------------------------------
Ran 0 tests in 0.000s

OK
```

## Why 3.15 installation fails

```
#9 4.974   error: subprocess-exited-with-error
#9 4.974   
#9 4.974   × Building wheel for pysha3 (pyproject.toml) did not run successfully.
#9 4.974   │ exit code: 1
#9 4.974   ╰─> [28 lines of output]
#9 4.974       /tmp/pip-build-env-ghjlvlor/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 4.974       !!
#9 4.974       
#9 4.974               ********************************************************************************
#9 4.974               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 4.974       
#9 4.974               License :: OSI Approved :: Python Software Foundation License
#9 4.974               License :: CC0 1.0 Universal (CC0 1.0) Public Domain Dedication
#9 4.974       
#9 4.974               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 4.974               ********************************************************************************
#9 4.974       
#9 4.974       !!
#9 4.974         self._finalize_license_expression()
#9 4.974       running bdist_wheel
```
