# Valid Case: datafold/sqeleton

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_database.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_database.py:5: in <module>
    import pytz
E   ModuleNotFoundError: No module named 'pytz'
____________________ ERROR collecting tests/test_mixins.py _____________________
/usr/local/lib/python3.7/site-packages/_pytest/python.py:617: in _importtestmodule
    mod = import_path(self.path, mode=importmode, root=self.config.rootpath)
/usr/local/lib/python3.7/site-packages/_pytest/pathlib.py:567: in import_path
    importlib.import_module(module_name)
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1006: in _gcd_import
    ???
<frozen importlib._bootstrap>:983: in _find_and_load
    ???
<frozen importlib._bootstrap>:967: in _find_and_load_unlocked
```

## Why 3.15 installation fails

```
#9 2.812   error: subprocess-exited-with-error
#9 2.812   
#9 2.812   × Preparing editable metadata (pyproject.toml) did not run successfully.
#9 2.812   │ exit code: 1
#9 2.812   ╰─> [16 lines of output]
#9 2.812       Traceback (most recent call last):
#9 2.812         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 2.812           main()
#9 2.812           ~~~~^^
#9 2.812         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 2.812           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 2.812                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 2.812         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 209, in prepare_metadata_for_build_editable
#9 2.812           return hook(metadata_directory, config_settings)
#9 2.812         File "/tmp/pip-build-env-10f5exyj/overlay/lib/python3.15/site-packages/poetry/core/masonry/api.py", line 42, in prepare_metadata_for_build_wheel
#9 2.812           poetry = Factory().create_poetry(Path.cwd(), with_groups=False)
#9 2.812         File "/tmp/pip-build-env-10f5exyj/overlay/lib/python3.15/site-packages/poetry/core/factory.py", line 58, in create_poetry
#9 2.812           raise RuntimeError("The Poetry configuration is invalid:\n" + message)
#9 2.812       RuntimeError: The Poetry configuration is invalid:
#9 2.812         - tool.poetry.documentation must be uri
```
