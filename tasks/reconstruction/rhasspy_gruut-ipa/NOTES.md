# Valid Case: rhasspy/gruut-ipa

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
ImportError while importing test module '/root/code/tests/test_accent.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
tests/test_accent.py:5: in <module>
    from gruut_ipa import Phonemes
gruut_ipa/__init__.py:2: in <module>
    from gruut_ipa.accent import GuessedPhonemes, guess_phonemes  # noqa: F401
gruut_ipa/accent.py:8: in <module>
    from gruut_ipa.distances import get_closest
gruut_ipa/distances.py:10: in <module>
    import numpy as np
E   ModuleNotFoundError: No module named 'numpy'
___________________ ERROR collecting tests/test_distances.py ___________________
ImportError while importing test module '/root/code/tests/test_distances.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
tests/test_distances.py:5: in <module>
    from gruut_ipa import get_closest
gruut_ipa/__init__.py:2: in <module>
    from gruut_ipa.accent import GuessedPhonemes, guess_phonemes  # noqa: F401
```

## Why 3.15 installation fails

```
#9 11.17   error: subprocess-exited-with-error
#9 11.17   
#9 11.17   × Building wheel for typed-ast (pyproject.toml) did not run successfully.
#9 11.17   │ exit code: 1
#9 11.17   ╰─> [22 lines of output]
#9 11.17       running bdist_wheel
#9 11.17       running build
#9 11.17       running build_py
#9 11.17       creating build/lib.linux-x86_64-cpython-315/typed_ast
#9 11.17       copying typed_ast/__init__.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 11.17       copying typed_ast/ast3.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 11.17       copying typed_ast/conversions.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 11.17       copying typed_ast/ast27.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 11.17       creating build/lib.linux-x86_64-cpython-315/typed_ast/tests
#9 11.17       copying ast3/tests/test_basics.py -> build/lib.linux-x86_64-cpython-315/typed_ast/tests
#9 11.17       running build_ext
#9 11.17       building '_ast27' extension
#9 11.17       gcc -fno-omit-frame-pointer -mno-omit-leaf-frame-pointer -fno-strict-overflow -Wsign-compare -DNDEBUG -g -O3 -Wall -fPIC -Iast27/Include -I/usr/local/include/python3.15 -c ast27/Custom/typed_ast.c -o build/temp.linux-x86_64-cpython-315/ast27/Custom/typed_ast.o
#9 11.17       In file included from /usr/local/include/python3.15/Python.h:69,
#9 11.17                        from ast27/Custom/typed_ast.c:1:
```
