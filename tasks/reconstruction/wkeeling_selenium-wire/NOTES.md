# Valid Case: wkeeling/selenium-wire

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
tests/end2end/test_end2end.py::test_update_json_post_request FAILED      [  4%]
tests/end2end/test_end2end.py::test_block_a_request ERROR                [  4%]
tests/end2end/test_end2end.py::test_mock_a_response ERROR                [  4%]
tests/end2end/test_end2end.py::test_upstream_http_proxy ERROR            [  5%]
tests/end2end/test_end2end.py::test_upstream_http_proxy_basic_auth FAILED [  5%]
tests/end2end/test_end2end.py::test_upstream_http_proxy_basic_auth_empty_pass FAILED [  5%]
tests/end2end/test_end2end.py::test_upstream_http_proxy_custom_auth FAILED [  6%]
tests/end2end/test_end2end.py::test_upstream_socks_proxy ERROR           [  6%]
tests/end2end/test_end2end.py::test_bypass_upstream_socks_proxy ERROR    [  6%]
tests/end2end/test_end2end.py::test_bypass_upstream_proxy_when_target_http ERROR [  7%]
tests/end2end/test_end2end.py::test_bypass_upstream_proxy_when_target_https ERROR [  7%]
tests/end2end/test_end2end.py::test_upstream_http_proxy_env_var ERROR    [  7%]
tests/end2end/test_end2end.py::test_no_auto_config FAILED                [  8%]
tests/end2end/test_end2end.py::test_no_auto_config_manual_proxy FAILED   [  8%]
tests/end2end/test_end2end.py::test_exclude_hosts FAILED                 [  8%]
tests/end2end/test_end2end.py::test_multiple_threads SKIPPED (Fails ...) [  9%]
tests/end2end/test_end2end.py::test_ignore_http_methods FAILED           [  9%]
tests/end2end/test_end2end.py::test_address_in_use FAILED                [  9%]
tests/end2end/test_end2end.py::test_har FAILED                           [ 10%]
tests/end2end/test_end2end.py::test_disable_capture FAILED               [ 10%]
```

## Why 3.15 installation fails

```
#9 32.51   error: subprocess-exited-with-error
#9 32.51   
#9 32.51   × installing build dependencies for zstandard did not run successfully.
#9 32.51   │ exit code: 1
#9 32.51   ╰─> [80 lines of output]
#9 32.51       Ignoring cffi: markers 'python_version <= "3.12"' don't match your environment
#9 32.51       Collecting cffi==1.17.0rc1
#9 32.51         Downloading cffi-1.17.0rc1.tar.gz (516 kB)
#9 32.51         Installing build dependencies: started
#9 32.51         Installing build dependencies: finished with status 'done'
#9 32.51         Getting requirements to build wheel: started
#9 32.51         Getting requirements to build wheel: finished with status 'done'
#9 32.51         Preparing metadata (pyproject.toml): started
#9 32.51         Preparing metadata (pyproject.toml): finished with status 'done'
#9 32.51       Collecting setuptools<69.0.0
#9 32.51         Downloading setuptools-68.2.2-py3-none-any.whl.metadata (6.3 kB)
#9 32.51       Collecting pycparser (from cffi==1.17.0rc1)
#9 32.51         Using cached pycparser-3.11-py3-none-any.whl.metadata (8.2 kB)
#9 32.51       Downloading setuptools-68.2.2-py3-none-any.whl (807 kB)
#9 32.51          ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 807.9/807.9 kB 548.0 kB/s  0:00:01
```
