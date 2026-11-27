# Valid Case: COALAIP/pycoalaip

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
E   TypeError: object of type 'MarkDecorator' has no len()
___________________ ERROR collecting tests/test_entities.py ____________________
/usr/local/lib/python3.7/site-packages/pluggy/_hooks.py:433: in __call__
    return self._hookexec(self.name, self._hookimpls, kwargs, firstresult)
/usr/local/lib/python3.7/site-packages/pluggy/_manager.py:112: in _hookexec
    return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
/usr/local/lib/python3.7/site-packages/_pytest/python.py:271: in pytest_pycollect_makeitem
    return list(collector._genfunctions(name, obj))
/usr/local/lib/python3.7/site-packages/_pytest/python.py:498: in _genfunctions
    self.ihook.pytest_generate_tests.call_extra(methods, dict(metafunc=metafunc))
/usr/local/lib/python3.7/site-packages/pluggy/_hooks.py:489: in call_extra
    return self._hookexec(self.name, hookimpls, kwargs, firstresult)
/usr/local/lib/python3.7/site-packages/pluggy/_manager.py:112: in _hookexec
    return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
/usr/local/lib/python3.7/site-packages/_pytest/python.py:150: in pytest_generate_tests
    metafunc.parametrize(*marker.args, **marker.kwargs, _param_mark=marker)
/usr/local/lib/python3.7/site-packages/_pytest/python.py:1308: in parametrize
    nodeid=self.definition.nodeid,
/usr/local/lib/python3.7/site-packages/_pytest/mark/structures.py:165: in _for_parametrize
    if len(param.values) != len(argnames):
```

## Why 3.15 installation fails

```
#9 22.36 Traceback (most recent call last):
#9 22.36   File "/usr/local/bin/pip", line 3, in <module>
#9 22.36     from pip import main
#9 22.36   File "/usr/local/lib/python3.15/site-packages/pip/__init__.py", line 21, in <module>
#9 22.36     from pip._vendor.requests.packages.urllib3.exceptions import DependencyWarning
#9 22.36   File "/usr/local/lib/python3.15/site-packages/pip/_vendor/requests/__init__.py", line 65, in <module>
#9 22.36     from . import utils
#9 22.36   File "/usr/local/lib/python3.15/site-packages/pip/_vendor/requests/utils.py", line 11, in <module>
#9 22.36     import cgi
#9 22.36 ModuleNotFoundError: No module named 'cgi'
#9 ERROR: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements_dev.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest" did not complete successfully: exit code: 1
------
 > [5/5] RUN pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements_dev.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest:
22.36 Traceback (most recent call last):
22.36   File "/usr/local/bin/pip", line 3, in <module>
22.36     from pip import main
22.36   File "/usr/local/lib/python3.15/site-packages/pip/__init__.py", line 21, in <module>
22.36     from pip._vendor.requests.packages.urllib3.exceptions import DependencyWarning
22.36   File "/usr/local/lib/python3.15/site-packages/pip/_vendor/requests/__init__.py", line 65, in <module>
22.36     from . import utils
```
