# Valid Case: tox-dev/tox-travis

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
def test_tox_subcommand_test_post_not_enabled(self, mocker):
E       fixture 'mocker' not found
>       available fixtures: cache, capfd, capfdbinary, caplog, capsys, capsysbinary, doctest_namespace, monkeypatch, pytestconfig, record_property, record_testsuite_property, record_xml_attribute, recwarn, tmp_path, tmp_path_factory, tmpdir, tmpdir_factory
>       use 'pytest --fixtures [testpath]' for help on them.

/root/code/tests/test_hooks.py:12
=========================== short test summary info ============================
ERROR tests/test_after.py::TestAfter::test_pull_request
ERROR tests/test_after.py::TestAfter::test_not_after_config_matches
ERROR tests/test_after.py::TestAfter::test_no_github_token
ERROR tests/test_after.py::TestAfter::test_travis_environment_build_id
ERROR tests/test_after.py::TestAfter::test_travis_environment_job_number
ERROR tests/test_after.py::TestAfter::test_travis_environment_api_url
ERROR tests/test_after.py::TestAfter::test_travis_env_polling_interval
ERROR tests/test_after.py::TestAfter::test_travis_env_passed
ERROR tests/test_after.py::TestAfter::test_travis_env_failed
ERROR tests/test_hacks.py::TestSessionSubcommandTest::test_subcommand_test_post_hook
ERROR tests/test_hooks.py::TestToxSubcommandTestPost::test_tox_subcommand_test_post_enabled
ERROR tests/test_hooks.py::TestToxSubcommandTestPost::test_tox_subcommand_test_post_not_enabled
=================== 43 passed, 1 xfailed, 12 errors in 4.56s ===================
```

## Why 3.15 installation fails

```
#9 3.138   error: subprocess-exited-with-error
#9 3.138   
#9 3.138   × Getting requirements to build editable did not run successfully.
#9 3.138   │ exit code: 1
#9 3.138   ╰─> [26 lines of output]
#9 3.138       Traceback (most recent call last):
#9 3.138         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 3.138           main()
#9 3.138           ~~~~^^
#9 3.138         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 3.138           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 3.138                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.138         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 157, in get_requires_for_build_editable
#9 3.138           return hook(config_settings)
#9 3.138         File "/tmp/pip-build-env-6velj_6h/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 481, in get_requires_for_build_editable
#9 3.138           return self.get_requires_for_build_wheel(config_settings)
#9 3.138                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
#9 3.138         File "/tmp/pip-build-env-6velj_6h/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 3.138           return self._get_build_requires(config_settings, requirements=[])
#9 3.138                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
