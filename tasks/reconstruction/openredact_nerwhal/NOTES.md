# Valid Case: openredact/nerwhal

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

tests make real network/HTTP calls (need external services or API keys)

```
tests/test_core.py::test_recognize FAILED                                [ 13%]
tests/test_core.py::test_recognize_with_statistical_ner FAILED           [ 14%]
tests/test_core.py::test_evaluate PASSED                                 [ 15%]
tests/test_core.py::test_boosting_confidence_with_context_words FAILED   [ 15%]
tests/test_entity_aligner.py::test_align_entities_with_tokens FAILED     [ 16%]
tests/test_scorer.py::test_f1 PASSED                                     [ 17%]
tests/test_scorer.py::test_f2 PASSED                                     [ 18%]
tests/test_scorer.py::test_precision PASSED                              [ 19%]
tests/test_scorer.py::test_recall PASSED                                 [ 20%]
tests/test_scorer.py::test_true_positives PASSED                         [ 21%]
tests/test_scorer.py::test_false_positives PASSED                        [ 22%]
tests/test_scorer.py::test_false_negatives PASSED                        [ 23%]
tests/test_tokenizer.py::test_simple_tokenization ERROR                  [ 23%]
tests/test_tokenizer.py::test_that_contractions_are_not_expanded ERROR   [ 24%]
tests/test_tokenizer.py::test_single_line_break ERROR                    [ 25%]
tests/test_tokenizer.py::test_double_line_breaks ERROR                   [ 26%]
tests/test_tokenizer.py::test_line_breaks_in_several_positions ERROR     [ 27%]
tests/test_types.py::test_minimal_config_from_json PASSED                [ 28%]
tests/test_types.py::test_full_config_from_json PASSED                   [ 29%]
tests/backends/test_entity_ruler_backend.py::test_single_recognizer FAILED [ 30%]
```

## Why 3.15 installation fails

```
#9 20.15   error: subprocess-exited-with-error
#9 20.15   
#9 20.15   × installing build dependencies for spacy did not run successfully.
#9 20.15   │ exit code: 1
#9 20.15   ╰─> [63 lines of output]
#9 20.15       Collecting setuptools
#9 20.15         Using cached setuptools-84.2.0-py3-none-any.whl.metadata (6.6 kB)
#9 20.15       Collecting wheel
#9 20.15         Using cached wheel-0.48.0-py3-none-any.whl.metadata (2.3 kB)
#9 20.15       Collecting cython>=0.25
#9 20.15         Using cached cython-3.3.0-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (28 kB)
#9 20.15       Collecting cymem<2.1.0,>=2.0.2
#9 20.15         Downloading cymem-2.0.11.tar.gz (10 kB)
#9 20.15         Installing build dependencies: started
#9 20.15         Installing build dependencies: finished with status 'done'
#9 20.15         Getting requirements to build wheel: started
#9 20.15         Getting requirements to build wheel: finished with status 'done'
#9 20.15         Preparing metadata (pyproject.toml): started
#9 20.15         Preparing metadata (pyproject.toml): finished with status 'done'
#9 20.15       Collecting preshed<3.1.0,>=3.0.2
```
