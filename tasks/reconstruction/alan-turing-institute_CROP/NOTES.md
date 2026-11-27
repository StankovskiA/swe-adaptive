# Valid Case: alan-turing-institute/CROP

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.10 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.10

unknown — check log output above for details

```
ConftestImportFailure: ModuleNotFoundError: No module named 'cropcore' (from /root/code/tests/conftest.py)
For more information see https://pluggy.readthedocs.io/en/stable/api_reference.html#pluggy.PluggyTeardownRaisedWarning
  config = pluginmanager.hook.pytest_cmdline_parse(
ImportError while loading conftest '/root/code/tests/conftest.py'.
tests/conftest.py:8: in <module>
    from webapp.app import create_app
webapp/app/__init__.py:9: in <module>
    from cropcore.constants import (
E   ModuleNotFoundError: No module named 'cropcore'
```

## Why 3.15 installation fails

```
#9 7.071   error: subprocess-exited-with-error
#9 7.071   
#9 7.071   × Getting requirements to build wheel did not run successfully.
#9 7.071   │ exit code: 1
#9 7.071   ╰─> [34 lines of output]
#9 7.071       /tmp/pip-build-env-f9f8ipq0/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 7.071       !!
#9 7.071       
#9 7.071               ********************************************************************************
#9 7.071               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 7.071       
#9 7.071               License :: OSI Approved :: GNU Library or Lesser General Public License (LGPL)
#9 7.071       
#9 7.071               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 7.071               ********************************************************************************
#9 7.071       
#9 7.071       !!
#9 7.071         self._finalize_license_expression()
#9 7.071       running egg_info
#9 7.071       writing psycopg2_binary.egg-info/PKG-INFO
```
