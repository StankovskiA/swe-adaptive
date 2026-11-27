# Valid Case: alisaifee/jira-cli

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
E   AttributeError: module 'urllib3.connectionpool' has no attribute 'VerifiedHTTPSConnection'
__________________ ERROR collecting tests/test_soap_bridge.py __________________
tests/test_soap_bridge.py:12: in <module>
    from .common_bridge_cases import BridgeTests, jiravcr
tests/common_bridge_cases.py:5: in <module>
    import vcr
/usr/local/lib/python3.7/site-packages/vcr/__init__.py:2: in <module>
    from .config import VCR
/usr/local/lib/python3.7/site-packages/vcr/config.py:10: in <module>
    from .cassette import Cassette
/usr/local/lib/python3.7/site-packages/vcr/cassette.py:10: in <module>
    from .patch import CassettePatcherBuilder
/usr/local/lib/python3.7/site-packages/vcr/patch.py:32: in <module>
    _VerifiedHTTPSConnection = cpool.VerifiedHTTPSConnection
E   AttributeError: module 'urllib3.connectionpool' has no attribute 'VerifiedHTTPSConnection'
=============================== warnings summary ===============================
jiracli/bridge/__init__.py:72
  /root/code/jiracli/bridge/__init__.py:72: DeprecationWarning: invalid escape sequence \w
    groups = re.compile("(%([\w]+))").findall(formatter)
```

## Why 3.15 installation fails

```
#9 4.465   error: subprocess-exited-with-error
#9 4.465   
#9 4.465   × Getting requirements to build wheel did not run successfully.
#9 4.465   │ exit code: 1
#9 4.465   ╰─> [43 lines of output]
#9 4.465       Downloading https://pypi.python.org/packages/source/s/setuptools/setuptools-1.4.tar.gz
#9 4.465       Extracting in /tmp/tmpfe7g1bbx
#9 4.465       Traceback (most recent call last):
#9 4.465         File "/tmp/pip-install-lpd3d0g4/suds-jurko_e9bac5b0715c4bfb82df2d3db2cf8cdd/ez_setup.py", line 130, in use_setuptools
#9 4.465           import pkg_resources
#9 4.465       ModuleNotFoundError: No module named 'pkg_resources'
#9 4.465       
#9 4.465       During handling of the above exception, another exception occurred:
#9 4.465       
#9 4.465       Traceback (most recent call last):
#9 4.465         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 4.465           main()
#9 4.465           ~~~~^^
#9 4.465         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 4.465           json_out["return_val"] = hook(**hook_input["kwargs"])
```
