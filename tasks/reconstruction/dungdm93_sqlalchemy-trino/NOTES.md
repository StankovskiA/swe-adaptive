# Valid Case: dungdm93/sqlalchemy-trino

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
ImportError while loading conftest '/root/code/conftest.py'.
conftest.py:1: in <module>
    import tests.assertions  # noqa
tests/assertions.py:1: in <module>
    from assertpy import add_extension, assert_that
E   ModuleNotFoundError: No module named 'assertpy'
```

## Why 3.15 installation fails

```
#9 91.96   error: subprocess-exited-with-error
#9 91.96   
#9 91.96   × Getting requirements to build editable did not run successfully.
#9 91.96   │ exit code: 1
#9 91.96   ╰─> [27 lines of output]
#9 91.96       /tmp/pip-build-env-dfesuwh4/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 91.96       !!
#9 91.96       
#9 91.96               ********************************************************************************
#9 91.96               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 91.96       
#9 91.96               License :: OSI Approved :: Apache Software License
#9 91.96       
#9 91.96               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 91.96               ********************************************************************************
#9 91.96       
#9 91.96       !!
#9 91.96         self._finalize_license_expression()
#9 91.96       error: Multiple top-level packages discovered in a flat-layout: ['hack', 'sqlalchemy_trino'].
#9 91.96
```
