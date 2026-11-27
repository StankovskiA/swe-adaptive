# Valid Case: encode/databases

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

tests require a running database service (env var or live DB)

```
E   AssertionError: TEST_DATABASE_URLS is not set.
E   assert 'TEST_DATABASE_URLS' in environ({'PATH': '/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOSTNAME': 'af70d6112...'LANG': 'C.UTF-8', 'GPG_KEY': 'E3FF2839C048B25C084DEBE9B26995E310250568', 'PYTHON_VERSION': '3.8.20', 'HOME': '/root'})
E    +  where environ({'PATH': '/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOSTNAME': 'af70d6112...'LANG': 'C.UTF-8', 'GPG_KEY': 'E3FF2839C048B25C084DEBE9B26995E310250568', 'PYTHON_VERSION': '3.8.20', 'HOME': '/root'}) = <module 'os' from '/usr/local/lib/python3.8/os.py'>.environ
___________________ ERROR collecting tests/test_databases.py ___________________
tests/test_databases.py:18: in <module>
    assert "TEST_DATABASE_URLS" in os.environ, "TEST_DATABASE_URLS is not set."
E   AssertionError: TEST_DATABASE_URLS is not set.
E   assert 'TEST_DATABASE_URLS' in environ({'PATH': '/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOSTNAME': 'af70d6112...'LANG': 'C.UTF-8', 'GPG_KEY': 'E3FF2839C048B25C084DEBE9B26995E310250568', 'PYTHON_VERSION': '3.8.20', 'HOME': '/root'})
E    +  where environ({'PATH': '/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOSTNAME': 'af70d6112...'LANG': 'C.UTF-8', 'GPG_KEY': 'E3FF2839C048B25C084DEBE9B26995E310250568', 'PYTHON_VERSION': '3.8.20', 'HOME': '/root'}) = <module 'os' from '/usr/local/lib/python3.8/os.py'>.environ
__________________ ERROR collecting tests/test_integration.py __________________
tests/test_integration.py:8: in <module>
    from tests.test_databases import DATABASE_URLS
<frozen importlib._bootstrap>:991: in _find_and_load
    ???
<frozen importlib._bootstrap>:975: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:671: in _load_unlocked
    ???
/usr/local/lib/python3.8/site-packages/_pytest/assertion/rewrite.py:168: in exec_module
    exec(co, module.__dict__)
```

## Why 3.15 installation fails

```
#9 10.61   error: subprocess-exited-with-error
#9 10.61   
#9 10.61   × Getting requirements to build wheel did not run successfully.
#9 10.61   │ exit code: 1
#9 10.61   ╰─> [24 lines of output]
#9 10.61       Traceback (most recent call last):
#9 10.61         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 10.61           main()
#9 10.61           ~~~~^^
#9 10.61         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 10.61           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 10.61                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 10.61         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 10.61           return hook(config_settings)
#9 10.61         File "/tmp/pip-build-env-p699kdq2/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 10.61           return self._get_build_requires(config_settings, requirements=[])
#9 10.61                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 10.61         File "/tmp/pip-build-env-p699kdq2/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 10.61           self.run_setup()
#9 10.61           ~~~~~~~~~~~~~~^^
```
