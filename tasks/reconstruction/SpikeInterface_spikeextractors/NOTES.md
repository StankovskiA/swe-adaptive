# Valid Case: SpikeInterface/spikeextractors

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
E   FileNotFoundError: [Errno 2] No such file or directory: 'git'
=============================== warnings summary ===============================
../../usr/local/lib/python3.8/site-packages/neo/core/spiketrain.py:160
  /usr/local/lib/python3.8/site-packages/neo/core/spiketrain.py:160: QuantitiesDeprecationWarning: The 'copy' argument in Quantity is deprecated and will be removed in the future. The argument has no effect since quantities-0.16.0 (to aid numpy-2.0 support).
    return pq.Quantity(times, units=units, dtype=dtype, copy=copy), dim

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
ERROR tests/test_gin_repo.py - FileNotFoundError: [Errno 2] No such file or d...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
========================= 1 warning, 1 error in 0.47s ==========================
```

## Why 3.15 installation fails

```
#9 4.240 ERROR: Exception:
#9 4.240 Traceback (most recent call last):
#9 4.240   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/base_command.py", line 109, in _run_wrapper
#9 4.240     status = _inner_run()
#9 4.240   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/base_command.py", line 102, in _inner_run
#9 4.240     return self.run(options, args)
#9 4.240            ~~~~~~~~^^^^^^^^^^^^^^^
#9 4.240   File "/usr/local/lib/python3.15/site-packages/pip/_internal/cli/req_command.py", line 106, in wrapper
#9 4.240     return func(self, options, args)
#9 4.240   File "/usr/local/lib/python3.15/site-packages/pip/_internal/commands/install.py", line 478, in run
#9 4.240     requirement_set = resolver.resolve(
#9 4.240         reqs, check_supported_wheels=not options.target_dir
#9 4.240     )
#9 4.240   File "/usr/local/lib/python3.15/site-packages/pip/_internal/resolution/resolvelib/resolver.py", line 103, in resolve
#9 4.240     result = self._result = resolver.resolve(
#9 4.240                             ~~~~~~~~~~~~~~~~^
#9 4.240         collected.requirements, max_rounds=limit_how_complex_resolution_can_be
#9 4.240         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 4.240     )
#9 4.240     ^
```
