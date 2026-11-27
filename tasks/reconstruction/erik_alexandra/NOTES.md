# Valid Case: erik/alexandra

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
tests/test_util.py::TestValidateCertificate::test_good_url_expired_cert FAILED [ 94%]
tests/test_util.py::TestValidateCertificate::test_request_validation SKIPPED [100%]

=================================== FAILURES ===================================
______________ TestValidateCertificate.test_good_url_expired_cert ______________

self = <urllib.request.HTTPSHandler object at 0x7aa3ad39a250>
http_class = <class 'http.client.HTTPSConnection'>
req = <urllib.request.Request object at 0x7aa3ad39a110>
http_conn_args = {'check_hostname': None, 'context': None}
host = 's3.amazonaws.com'
h = <http.client.HTTPSConnection object at 0x7aa3ad39a810>

    def do_open(self, http_class, req, **http_conn_args):
        """Return an HTTPResponse object for the request, using http_class.
    
            http_class must implement the HTTPConnection API from http.client.
            """
        host = req.host
        if not host:
```

## Why 3.15 installation fails

```
#9 11.69   error: subprocess-exited-with-error
#9 11.69   
#9 11.69   × Building wheel for cffi (pyproject.toml) did not run successfully.
#9 11.69   │ exit code: 1
#9 11.69   ╰─> [31 lines of output]
#9 11.69       running bdist_wheel
#9 11.69       running build
#9 11.69       running build_py
#9 11.69       creating build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/vengine_gen.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/error.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/api.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/__init__.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/vengine_cpy.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/commontypes.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/verifier.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/model.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/cffi_opcode.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/cparser.py -> build/lib.linux-x86_64-cpython-315/cffi
#9 11.69       copying cffi/recompiler.py -> build/lib.linux-x86_64-cpython-315/cffi
```
