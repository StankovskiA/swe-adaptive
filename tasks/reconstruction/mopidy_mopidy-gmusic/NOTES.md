# Valid Case: mopidy/mopidy-gmusic

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_extension.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_extension.py:5: in <module>
    from mopidy_gmusic import backend as backend_lib
mopidy_gmusic/backend.py:13: in <module>
    from .scrobbler_frontend import GMusicScrobblerListener
mopidy_gmusic/scrobbler_frontend.py:5: in <module>
    from mopidy import core, listener
/usr/local/lib/python3.7/site-packages/mopidy/core/__init__.py:2: in <module>
    from .actor import Core
/usr/local/lib/python3.7/site-packages/mopidy/core/actor.py:8: in <module>
    from mopidy import audio, backend, mixer
/usr/local/lib/python3.7/site-packages/mopidy/audio/__init__.py:2: in <module>
    from .actor import Audio
/usr/local/lib/python3.7/site-packages/mopidy/audio/actor.py:8: in <module>
    from mopidy.audio import tags as tags_lib
/usr/local/lib/python3.7/site-packages/mopidy/audio/tags.py:7: in <module>
```

## Why 3.15 installation fails

```
#9 10.40   error: subprocess-exited-with-error
#9 10.40   
#9 10.40   × installing build dependencies for pygobject did not run successfully.
#9 10.40   │ exit code: 1
#9 10.40   ╰─> [77 lines of output]
#9 10.40       Collecting meson-python>=0.12.1
#9 10.40         Downloading meson_python-0.22.1-py3-none-any.whl.metadata (2.1 kB)
#9 10.40       Collecting pycairo>=1.16
#9 10.40         Downloading pycairo-1.29.2.tar.gz (666 kB)
#9 10.40            ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 666.3/666.3 kB 18.3 MB/s  0:00:00
#9 10.40         Installing build dependencies: started
#9 10.40         Installing build dependencies: finished with status 'done'
#9 10.40         Getting requirements to build wheel: started
#9 10.40         Getting requirements to build wheel: finished with status 'done'
#9 10.40         Installing backend dependencies: started
#9 10.40         Installing backend dependencies: finished with status 'done'
#9 10.40         Preparing metadata (pyproject.toml): started
#9 10.40         Preparing metadata (pyproject.toml): finished with status 'error'
#9 10.40         error: subprocess-exited-with-error
#9 10.40
```
