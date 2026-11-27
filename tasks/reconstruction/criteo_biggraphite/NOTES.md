# Valid Case: criteo/biggraphite

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_accessor.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_accessor.py:20: in <module>
    import mock
E   ModuleNotFoundError: No module named 'mock'
_______________ ERROR collecting tests/test_accessor_factory.py ________________
ImportError while importing test module '/root/code/tests/test_accessor_factory.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_accessor_factory.py:19: in <module>
    import mock
E   ModuleNotFoundError: No module named 'mock'
__________________ ERROR collecting tests/test_glob_utils.py ___________________
ImportError while importing test module '/root/code/tests/test_glob_utils.py'.
Hint: make sure your test modules/packages have valid Python names.
```

## Why 3.15 installation fails

```
#9 5.886   error: subprocess-exited-with-error
#9 5.886   
#9 5.886   × Getting requirements to build wheel did not run successfully.
#9 5.886   │ exit code: 1
#9 5.886   ╰─> [43 lines of output]
#9 5.886       Downloading https://pypi.python.org/packages/source/s/setuptools/setuptools-0.9.6.tar.gz
#9 5.886       Extracting in /tmp/tmp2csrd1qf
#9 5.886       Traceback (most recent call last):
#9 5.886         File "/tmp/pip-install-hwexekci/cassandra-driver_6849b4efe19e458e9ad42382afcddd80/ez_setup.py", line 114, in use_setuptools
#9 5.886           import pkg_resources
#9 5.886       ModuleNotFoundError: No module named 'pkg_resources'
#9 5.886       
#9 5.886       During handling of the above exception, another exception occurred:
#9 5.886       
#9 5.886       Traceback (most recent call last):
#9 5.886         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 5.886           main()
#9 5.886           ~~~~^^
#9 5.886         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 5.886           json_out["return_val"] = hook(**hook_input["kwargs"])
```
