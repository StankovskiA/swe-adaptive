# Valid Case: moshi4/GBKviz

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
E   TypeError: Descriptors cannot be created directly.
    If this call came from a _pb2.py file, your generated code is out of date and must be regenerated with protoc >= 3.19.0.
    If you cannot immediately regenerate your protos, some other possible workarounds are:
     1. Downgrade the protobuf package to 3.20.x or lower.
     2. Set PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION=python (but this will use pure-Python parsing and will be much slower).
    
    More information: https://developers.google.com/protocol-buffers/docs/news/2022-05-06#python-updates
_________________ ERROR collecting tests/test_genome_align.py __________________
E   TypeError: Descriptors cannot be created directly.
    If this call came from a _pb2.py file, your generated code is out of date and must be regenerated with protoc >= 3.19.0.
    If you cannot immediately regenerate your protos, some other possible workarounds are:
     1. Downgrade the protobuf package to 3.20.x or lower.
     2. Set PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION=python (but this will use pure-Python parsing and will be much slower).
    
    More information: https://developers.google.com/protocol-buffers/docs/news/2022-05-06#python-updates

---------- coverage: platform linux, python 3.8.20-final-0 -----------
Name                             Stmts   Miss  Cover
----------------------------------------------------
src/gbkviz/align_coord.py           73     44    40%
```

## Why 3.15 installation fails

```
#9 4.460   error: subprocess-exited-with-error
#9 4.460   
#9 4.460   × Getting requirements to build wheel did not run successfully.
#9 4.460   │ exit code: 1
#9 4.460   ╰─> [10 lines of output]
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: ================================================
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: Attempting build of _rl_accel
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: extensions from 'src/rl_addons/rl_accel'
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: ================================================
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: ===================================================
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: Attempting build of _renderPM
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: extensions from 'src/rl_addons/renderPM'
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: ===================================================
#9 4.460       ##### setup-python-3.15.0-linux-x86_64: will use package libart 2.3.21
#9 4.460       !!!!! cannot find ft2build.h
#9 4.460       [end of output]
#9 4.460   
#9 4.460   note: This error originates from a subprocess, and is likely not a problem with pip.
#9 4.460 ERROR: Failed to build 'reportlab' when getting requirements to build wheel
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -e .  && pip install pytest pytest-cov" did not complete successfully: exit code: 1
```
