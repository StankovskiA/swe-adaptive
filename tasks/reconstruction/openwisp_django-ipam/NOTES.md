# Valid Case: openwisp/django-ipam

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
============================= test session starts ==============================
platform linux -- Python 3.7.17, pytest-7.4.4, pluggy-1.2.0 -- /usr/local/bin/python
cachedir: .pytest_cache
rootdir: /root/code
collecting ... collected 0 items

============================ no tests ran in 0.00s =============================
```

## Why 3.15 installation fails

```
#9 8.750   error: subprocess-exited-with-error
#9 8.750   
#9 8.750   × Getting requirements to build editable did not run successfully.
#9 8.750   │ exit code: 1
#9 8.750   ╰─> [59 lines of output]
#9 8.750       /tmp/pip-build-env-kyq4z14z/overlay/lib/python3.15/site-packages/setuptools/dist.py:599: SetuptoolsDeprecationWarning: Invalid dash-separated key 'license-file' in 'metadata' (setup.cfg), please use the underscore name 'license_file' instead.
#9 8.750       !!
#9 8.750       
#9 8.750               ********************************************************************************
#9 8.750               Usage of dash-separated 'license-file' will not be supported in future
#9 8.750               versions. Please use the underscore name 'license_file' instead.
#9 8.750       
#9 8.750       
#9 8.750               Available configuration options are listed in:
#9 8.750               https://setuptools.pypa.io/en/latest/userguide/declarative_config.html
#9 8.750       
#9 8.750               This deprecation is overdue, please update your project and remove deprecated
#9 8.750               calls to avoid build errors in the future.
#9 8.750       
#9 8.750               See https://github.com/pypa/setuptools/discussions/5011 for details.
```
