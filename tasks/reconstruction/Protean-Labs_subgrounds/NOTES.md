# Valid Case: Protean-Labs/subgrounds

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
ImportError while loading conftest '/root/code/tests/conftest.py'.
tests/conftest.py:4: in <module>
    from subgrounds.schema import (SchemaMeta, TypeMeta,  # input_value_of_argument
subgrounds/__init__.py:1: in <module>
    from subgrounds.subgrounds import Subgrounds
subgrounds/subgrounds.py:13: in <module>
    import pandas as pd
/usr/local/lib/python3.10/site-packages/pandas/__init__.py:22: in <module>
    from pandas.compat import is_numpy_dev as _is_numpy_dev  # pyright: ignore # noqa:F401
/usr/local/lib/python3.10/site-packages/pandas/compat/__init__.py:18: in <module>
    from pandas.compat.numpy import (
/usr/local/lib/python3.10/site-packages/pandas/compat/numpy/__init__.py:4: in <module>
    from pandas.util.version import Version
/usr/local/lib/python3.10/site-packages/pandas/util/__init__.py:2: in <module>
    from pandas.util._decorators import (  # noqa:F401
/usr/local/lib/python3.10/site-packages/pandas/util/_decorators.py:14: in <module>
    from pandas._libs.properties import cache_readonly
/usr/local/lib/python3.10/site-packages/pandas/_libs/__init__.py:13: in <module>
    from pandas._libs.interval import Interval
pandas/_libs/interval.pyx:1: in init pandas._libs.interval
```

## Why 3.15 installation fails

```
#9 5.410   error: subprocess-exited-with-error
#9 5.410   
#9 5.410   × Getting requirements to build wheel did not run successfully.
#9 5.410   │ exit code: 1
#9 5.410   ╰─> [23 lines of output]
#9 5.410       Traceback (most recent call last):
#9 5.410         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 5.410           main()
#9 5.410           ~~~~^^
#9 5.410         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 5.410           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 5.410                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 5.410         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 5.410           return hook(config_settings)
#9 5.410         File "/tmp/pip-build-env-4g0pqxbj/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 5.410           return self._get_build_requires(config_settings, requirements=[])
#9 5.410                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 5.410         File "/tmp/pip-build-env-4g0pqxbj/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 5.410           self.run_setup()
#9 5.410           ~~~~~~~~~~~~~~^^
```
