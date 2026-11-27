# Valid Case: verilab/veripress

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.9 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.9

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
ImportError while importing test module '/root/code/tests/test_api.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
tests/test_api.py:3: in <module>
    from flask import make_response, jsonify, Response
/usr/local/lib/python3.7/site-packages/flask/__init__.py:14: in <module>
    from jinja2 import escape
/usr/local/lib/python3.7/site-packages/jinja2/__init__.py:12: in <module>
    from .environment import Environment
/usr/local/lib/python3.7/site-packages/jinja2/environment.py:25: in <module>
    from .defaults import BLOCK_END_STRING
/usr/local/lib/python3.7/site-packages/jinja2/defaults.py:3: in <module>
    from .filters import FILTERS as DEFAULT_FILTERS  # noqa: F401
/usr/local/lib/python3.7/site-packages/jinja2/filters.py:13: in <module>
    from markupsafe import soft_unicode
E   ImportError: cannot import name 'soft_unicode' from 'markupsafe' (/usr/local/lib/python3.7/site-packages/markupsafe/__init__.py)
___________________ ERROR collecting tests/test_app_cache.py ___________________
ImportError while importing test module '/root/code/tests/test_app_cache.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
```

## Why 3.15 installation fails

```
#9 11.41   error: subprocess-exited-with-error
#9 11.41   
#9 11.41   × Getting requirements to build wheel did not run successfully.
#9 11.41   │ exit code: 1
#9 11.41   ╰─> [78 lines of output]
#9 11.41       /tmp/pip-build-env-vjjjoc4l/overlay/lib/python3.15/site-packages/wheel/bdist_wheel.py:4: FutureWarning: The 'wheel' package is no longer the canonical location of the 'bdist_wheel' command, and will be removed in a future release. Please update to setuptools v70.1 or later which contains an integrated version of this command.
#9 11.41         warn(
#9 11.41       /tmp/pip-build-env-vjjjoc4l/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 11.41       !!
#9 11.41       
#9 11.41               ********************************************************************************
#9 11.41               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 11.41       
#9 11.41               License :: OSI Approved :: MIT License
#9 11.41       
#9 11.41               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 11.41               ********************************************************************************
#9 11.41       
#9 11.41       !!
#9 11.41         self._finalize_license_expression()
```
