# Valid Case: facebookresearch/mega

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_average_checkpoints.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_average_checkpoints.py:17: in <module>
    from scripts.average_checkpoints import average_checkpoints
scripts/average_checkpoints.py:13: in <module>
    from fairseq.file_io import PathManager
fairseq/__init__.py:17: in <module>
    import fairseq.criterions  # noqa
fairseq/criterions/__init__.py:10: in <module>
    from fairseq.criterions.fairseq_criterion import FairseqCriterion, LegacyFairseqCriterion
fairseq/criterions/fairseq_criterion.py:11: in <module>
    from fairseq import metrics, utils
fairseq/utils.py:21: in <module>
    from fairseq.data import iterators
fairseq/data/__init__.py:15: in <module>
    from .audio.speech_commands_dataset import SpeechCommandsDataset
fairseq/data/audio/speech_commands_dataset.py:23: in <module>
```

## Why 3.15 installation fails

```
#9 8.256 ERROR: Ignored the following versions that require a different python version: 1.21.2 Requires-Python >=3.7,<3.11; 1.21.3 Requires-Python >=3.7,<3.11; 1.21.4 Requires-Python >=3.7,<3.11; 1.21.5 Requires-Python >=3.7,<3.11; 1.21.6 Requires-Python >=3.7,<3.11; 1.26.0 Requires-Python >=3.9,<3.13; 1.26.1 Requires-Python >=3.9,<3.13
#9 8.257 ERROR: Could not find a version that satisfies the requirement torch (from fairseq) (from versions: none)
#9 8.257 ERROR: No matching distribution found for torch
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -e .  && pip install pytest:
7.895 Collecting numpy (from fairseq==0.9.0)
7.897   Using cached numpy-2.5.4-cp315-cp315-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (6.6 kB)
8.153 Collecting regex (from fairseq==0.9.0)
8.166   Downloading regex-2026.9.29-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (40 kB)
8.197 Collecting sacrebleu (from fairseq==0.9.0)
8.205   Downloading sacrebleu-2.6.0-py3-none-any.whl.metadata (39 kB)
8.256 INFO: pip is looking at multiple versions of fairseq to determine which version is compatible with other requirements. This could take a while.
8.256 ERROR: Ignored the following versions that require a different python version: 1.21.2 Requires-Python >=3.7,<3.11; 1.21.3 Requires-Python >=3.7,<3.11; 1.21.4 Requires-Python >=3.7,<3.11; 1.21.5 Requires-Python >=3.7,<3.11; 1.21.6 Requires-Python >=3.7,<3.11; 1.26.0 Requires-Python >=3.9,<3.13; 1.26.1 Requires-Python >=3.9,<3.13
8.257 ERROR: Could not find a version that satisfies the requirement torch (from fairseq) (from versions: none)
8.257 ERROR: No matching distribution found for torch
------
_Dockerfile_tmp_facebookresearch_mega_28496:5
--------------------
   4 |     COPY . .
```
