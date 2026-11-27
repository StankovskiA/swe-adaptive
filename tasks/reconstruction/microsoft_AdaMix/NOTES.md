# Valid Case: microsoft/AdaMix

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.9 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.9

unknown — check log output above for details

```
Traceback (most recent call last):
  File "/usr/local/bin/pytest", line 8, in <module>
    sys.exit(console_main())
  File "/usr/local/lib/python3.7/site-packages/_pytest/config/__init__.py", line 192, in console_main
    code = main()
  File "/usr/local/lib/python3.7/site-packages/_pytest/config/__init__.py", line 150, in main
    config = _prepareconfig(args, plugins)
  File "/usr/local/lib/python3.7/site-packages/_pytest/config/__init__.py", line 332, in _prepareconfig
    pluginmanager=pluginmanager, args=args
  File "/usr/local/lib/python3.7/site-packages/pluggy/_hooks.py", line 433, in __call__
    return self._hookexec(self.name, self._hookimpls, kwargs, firstresult)
  File "/usr/local/lib/python3.7/site-packages/pluggy/_manager.py", line 112, in _hookexec
    return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
  File "/usr/local/lib/python3.7/site-packages/pluggy/_callers.py", line 133, in _multicall
    teardown[0].send(outcome)
  File "/usr/local/lib/python3.7/site-packages/_pytest/helpconfig.py", line 104, in pytest_cmdline_parse
    config: Config = outcome.get_result()
  File "/usr/local/lib/python3.7/site-packages/pluggy/_result.py", line 108, in get_result
    raise exc.with_traceback(exc.__traceback__)
  File "/usr/local/lib/python3.7/site-packages/pluggy/_callers.py", line 80, in _multicall
```

## Why 3.15 installation fails

```
#9 5.553   error: subprocess-exited-with-error
#9 5.553   
#9 5.553   × Building wheel for tokenizers (pyproject.toml) did not run successfully.
#9 5.553   │ exit code: 1
#9 5.553   ╰─> [62 lines of output]
#9 5.553       /tmp/pip-build-env-gapjvp1s/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 5.553       !!
#9 5.553       
#9 5.553               ********************************************************************************
#9 5.553               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 5.553       
#9 5.553               License :: OSI Approved :: Apache Software License
#9 5.553       
#9 5.553               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 5.553               ********************************************************************************
#9 5.553       
#9 5.553       !!
#9 5.553         self._finalize_license_expression()
#9 5.553       running bdist_wheel
#9 5.553       running build
```
