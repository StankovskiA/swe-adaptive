# Valid Case: koaning/whatlies

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_embeddingset.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_embeddingset.py:5: in <module>
    from spacy.vocab import Vocab
E   ModuleNotFoundError: No module named 'spacy'
_________________ ERROR collecting tests/test_transformers.py __________________
ImportError while importing test module '/root/code/tests/test_transformers.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_transformers.py:40: in <module>
    lang = SpacyLanguage("en_core_web_sm")
whatlies/error.py:22: in __call__
    raise ModuleNotFoundError(self.msg)
E   ModuleNotFoundError: In order to use SpacyLanguage you'll need to install via;
E
```

## Why 3.15 installation fails

```
#9 7.367   error: subprocess-exited-with-error
#9 7.367   
#9 7.367   × Preparing metadata (pyproject.toml) did not run successfully.
#9 7.367   │ exit code: 1
#9 7.367   ╰─> [91 lines of output]
#9 7.367       /tmp/pip-build-env-x2mow_bw/overlay/lib/python3.15/site-packages/setuptools/_distutils/dist.py:318: UserWarning: Unknown distribution option: 'test_suite'
#9 7.367         warnings.warn(msg)
#9 7.367       /tmp/pip-build-env-x2mow_bw/overlay/lib/python3.15/site-packages/setuptools/_distutils/dist.py:318: UserWarning: Unknown distribution option: 'tests_require'
#9 7.367         warnings.warn(msg)
#9 7.367       /tmp/pip-build-env-x2mow_bw/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 7.367       !!
#9 7.367       
#9 7.367               ********************************************************************************
#9 7.367               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 7.367       
#9 7.367               License :: OSI Approved :: GNU Lesser General Public License v2 or later (LGPLv2+)
#9 7.367       
#9 7.367               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 7.367               ********************************************************************************
#9 7.367
```
