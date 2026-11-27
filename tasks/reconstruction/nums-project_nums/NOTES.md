# Valid Case: nums-project/nums

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
E   ModuleNotFoundError: No module named 'dask'

The above exception was the direct cause of the following exception:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1006: in _gcd_import
    ???
<frozen importlib._bootstrap>:983: in _find_and_load
    ???
<frozen importlib._bootstrap>:967: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:677: in _load_unlocked
    ???
/usr/local/lib/python3.7/site-packages/_pytest/assertion/rewrite.py:186: in exec_module
    exec(co, module.__dict__)
tests/experimental/optimizer/conftest.py:32: in <module>
    from nums.experimental.nums_dask.dask_backend import DaskBackend
nums/experimental/nums_dask/dask_backend.py:27: in <module>
    ) from e
E   Exception: Unable to import dask. Install dask with command 'pip install dask[complete]'
```

## Why 3.15 installation fails

```
#9 2.955 ERROR: Exception:
#9 2.955 Traceback (most recent call last):
#9 2.955   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/base_command.py", line 109, in _run_wrapper
#9 2.955     status = _inner_run()
#9 2.955   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/base_command.py", line 102, in _inner_run
#9 2.955     return self.run(options, args)
#9 2.955            ~~~~~~~~^^^^^^^^^^^^^^^
#9 2.955   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/req_command.py", line 106, in wrapper
#9 2.955     return func(self, options, args)
#9 2.955   File "/usr/local/lib/python3.15/site-packages/pip/_internal/commands/install.py", line 478, in run
#9 2.955     requirement_set = resolver.resolve(
#9 2.955         reqs, check_supported_wheels=not options.target_dir
#9 2.955     )
#9 2.955   File "/usr/local/lib/python3.15/site-packages/pip/_internal/resolution/resolvelib/resolver.py", line 82, in resolve
#9 2.955     collected = self.factory.collect_root_requirements(root_reqs)
#9 2.955   File "/usr/local/lib/python3.15/site-packages/pip/_internal/resolution/resolvelib/factory.py", line 563, in collect_root_requirements
#9 2.955     reqs = list(
#9 2.955         self._make_requirements_from_install_req(
#9 2.955     ...<2 lines>...
#9 2.955         )
```
