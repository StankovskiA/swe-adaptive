# Valid Case: NCAR/PyReshaper

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
ImportError while importing test module '/root/code/tests/test_cli_parallel.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.8/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_cli_parallel.py:13: in <module>
    from .checks import check_outfile
tests/checks.py:8: in <module>
    import numpy as np
E   ModuleNotFoundError: No module named 'numpy'
___________________ ERROR collecting tests/test_iobackend.py ___________________
ImportError while importing test module '/root/code/tests/test_iobackend.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.8/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_iobackend.py:10: in <module>
    import netCDF4
E   ModuleNotFoundError: No module named 'netCDF4'
___________________ ERROR collecting tests/test_reshaper.py ____________________
```

## Why 3.15 installation fails

```
#9 3.247   error: subprocess-exited-with-error
#9 3.247   
#9 3.247   × Getting requirements to build wheel did not run successfully.
#9 3.247   │ exit code: 1
#9 3.247   ╰─> [33 lines of output]
#9 3.247       /tmp/pip-install-kwx5fy0h/asaptools_fcfe8ecfc0654f14ba10a18c858876ed/versioneer.py:564: SyntaxWarning: "\s" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\s"? A raw string is also an option.
#9 3.247         mo = re.search(r'=\s*"(.*)"', line)
#9 3.247       Traceback (most recent call last):
#9 3.247         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 3.247           main()
#9 3.247           ~~~~^^
#9 3.247         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 3.247           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 3.247                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.247         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 3.247           return hook(config_settings)
#9 3.247         File "/tmp/pip-build-env-ct3zqkkl/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 3.247           return self._get_build_requires(config_settings, requirements=[])
#9 3.247                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.247         File "/tmp/pip-build-env-ct3zqkkl/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
```
