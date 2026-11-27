# Valid Case: FederalLab/OpenFed

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_paillier_crypto.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_paillier_crypto.py:14: in <module>
    from torchvision.datasets import MNIST
E   ModuleNotFoundError: No module named 'torchvision'
___________________ ERROR collecting tests/test_simulator.py ___________________
ImportError while importing test module '/root/code/tests/test_simulator.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_simulator.py:12: in <module>
    from torchvision.datasets import MNIST
E   ModuleNotFoundError: No module named 'torchvision'
_____________ ERROR collecting tests/test_data/test_partitioner.py _____________
ImportError while importing test module '/root/code/tests/test_data/test_partitioner.py'.
Hint: make sure your test modules/packages have valid Python names.
```

## Why 3.15 installation fails

```
#9 1.979 ERROR: Could not find a version that satisfies the requirement torch (from versions: none)
#9 1.979 ERROR: No matching distribution found for torch
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -r requirements.txt -r requirements/test.txt  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -r requirements.txt -r requirements/test.txt  && pip install -e .  && pip install pytest:
1.284 Requirement already satisfied: pip in /usr/local/lib/python3.15/site-packages (26.2.1)
1.378 WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
1.778 Collecting addict (from -r requirements.txt (line 1))
1.873   Downloading addict-2.4.0-py3-none-any.whl.metadata (1.0 kB)
1.925 Collecting prettytable (from -r requirements.txt (line 2))
1.938   Downloading prettytable-3.18.0-py3-none-any.whl.metadata (37 kB)
1.979 ERROR: Could not find a version that satisfies the requirement torch (from versions: none)
1.979 ERROR: No matching distribution found for torch
------
_Dockerfile_tmp_FederalLab_OpenFed_28496:5
--------------------
   4 |     COPY . .
   5 | >>> RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip \
   6 | >>>  && pip install -r requirements.txt -r requirements/test.txt \
   7 | >>>  && pip install -e . \
```
