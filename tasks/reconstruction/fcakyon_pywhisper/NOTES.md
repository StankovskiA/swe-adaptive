# Valid Case: fcakyon/pywhisper

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
tests/test_transcribe.py::test_transcribe[tiny.en] FAILED                [ 70%]
tests/test_transcribe.py::test_transcribe[tiny] FAILED                   [ 80%]
tests/test_transcribe.py::test_transcribe[base.en] FAILED                [ 90%]
tests/test_transcribe.py::test_transcribe[base] FAILED                   [100%]

=================================== FAILURES ===================================
___________________________ test_transcribe[tiny.en] ___________________________

self = <urllib.request.HTTPSHandler object at 0x7d5ea3bacd00>
http_class = <class 'http.client.HTTPSConnection'>
req = <urllib.request.Request object at 0x7d5ea51c1df0>
http_conn_args = {'check_hostname': None, 'context': None}
host = 'openaipublic.azureedge.net'
h = <http.client.HTTPSConnection object at 0x7d5ea3bac8e0>

    def do_open(self, http_class, req, **http_conn_args):
        """Return an HTTPResponse object for the request, using http_class.
    
        http_class must implement the HTTPConnection API from http.client.
        """
```

## Why 3.15 installation fails

```
#9 2.502 ERROR: Ignored the following versions that require a different python version: 1.21.2 Requires-Python >=3.7,<3.11; 1.21.3 Requires-Python >=3.7,<3.11; 1.21.4 Requires-Python >=3.7,<3.11; 1.21.5 Requires-Python >=3.7,<3.11; 1.21.6 Requires-Python >=3.7,<3.11; 1.26.0 Requires-Python >=3.9,<3.13; 1.26.1 Requires-Python >=3.9,<3.13
#9 2.503 ERROR: Could not find a version that satisfies the requirement torch (from versions: none)
#9 2.503 ERROR: No matching distribution found for torch
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -r requirements.txt  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -r requirements.txt  && pip install -e .  && pip install pytest:
1.769 Requirement already satisfied: pip in /usr/local/lib/python3.15/site-packages (26.2.1)
1.994 WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
2.464 Collecting numpy (from -r requirements.txt (line 1))
2.468   Using cached numpy-2.5.4-cp315-cp315-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (6.6 kB)
2.502 ERROR: Ignored the following versions that require a different python version: 1.21.2 Requires-Python >=3.7,<3.11; 1.21.3 Requires-Python >=3.7,<3.11; 1.21.4 Requires-Python >=3.7,<3.11; 1.21.5 Requires-Python >=3.7,<3.11; 1.21.6 Requires-Python >=3.7,<3.11; 1.26.0 Requires-Python >=3.9,<3.13; 1.26.1 Requires-Python >=3.9,<3.13
2.503 ERROR: Could not find a version that satisfies the requirement torch (from versions: none)
2.503 ERROR: No matching distribution found for torch
------
_Dockerfile_tmp_fcakyon_pywhisper_28496:5
--------------------
   4 |     COPY . .
   5 | >>> RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip \
   6 | >>>  && pip install -r requirements.txt \
   7 | >>>  && pip install -e . \
```
