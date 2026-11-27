# Valid Case: gak/pycallgraph

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
E   AttributeError: 'dict' object has no attribute 'iteritems'
=========================== short test summary info ============================
ERROR test/test_decorators.py - AttributeError: 'dict' object has no attribut...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
=============================== 1 error in 0.06s ===============================
```

## Why 3.15 installation fails

```
#9 2.610   error: subprocess-exited-with-error
#9 2.610   
#9 2.610   × Getting requirements to build editable did not run successfully.
#9 2.610   │ exit code: 1
#9 2.610   ╰─> [16 lines of output]
#9 2.610       <string>:7: SetuptoolsDeprecationWarning: The test command is disabled and references to it are deprecated.
#9 2.610       !!
#9 2.610       
#9 2.610               ********************************************************************************
#9 2.610               Please remove any references to `setuptools.command.test` in all supported versions of the affected package.
#9 2.610       
#9 2.610               This deprecation is overdue, please update your project and remove deprecated
#9 2.610               calls to avoid build errors in the future.
#9 2.610               ********************************************************************************
#9 2.610       
#9 2.610       !!
#9 2.610       /root/code/pycallgraph/output/output.py:100: SyntaxWarning: "\A" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\A"? A raw string is also an option.
#9 2.610         regex_user_expand = re.compile('\A~')
#9 2.610       /tmp/pip-build-env-acq7apow/overlay/lib/python3.15/site-packages/setuptools/_distutils/dist.py:318: UserWarning: Unknown distribution option: 'tests_require'
#9 2.610         warnings.warn(msg)
```
