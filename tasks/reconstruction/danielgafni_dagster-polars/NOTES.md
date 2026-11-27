# Valid Case: danielgafni/dagster-polars

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
ImportError while loading conftest '/root/code/tests/conftest.py'.
tests/conftest.py:13: in <module>
    from dagster_polars import BasePolarsUPathIOManager, PolarsDeltaIOManager, PolarsParquetIOManager
E   ImportError: cannot import name 'PolarsDeltaIOManager' from 'dagster_polars' (/root/code/dagster_polars/__init__.py)
```

## Why 3.15 installation fails

```
#9 19.75   error: subprocess-exited-with-error
#9 19.75   
#9 19.75   × Building wheel for pendulum (pyproject.toml) did not run successfully.
#9 19.75   │ exit code: 1
#9 19.75   ╰─> [44 lines of output]
#9 19.75       The "poetry.dev-dependencies" section is deprecated and will be removed in a future version. Use "poetry.group.dev.dependencies" instead.
#9 19.75       Traceback (most recent call last):
#9 19.75         File "/tmp/pip-install-pn96awej/pendulum_2d752ace14484fbcb4ede365d27e2e21/build.py", line 5, in <module>
#9 19.75           from distutils.command.build_ext import build_ext
#9 19.75       ModuleNotFoundError: No module named 'distutils'
#9 19.75       Traceback (most recent call last):
#9 19.75         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 19.75           main()
#9 19.75           ~~~~^^
#9 19.75         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 19.75           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 19.75                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 19.75         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 280, in build_wheel
#9 19.75           return _build_backend().build_wheel(
#9 19.75                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
```
