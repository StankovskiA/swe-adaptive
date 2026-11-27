# Valid Case: aesara-devs/aeppl

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
TIMEOUT
```

## Why 3.15 installation fails

```
#9 20.78   error: subprocess-exited-with-error
#9 20.78   
#9 20.78   × Building wheel for typed-ast (pyproject.toml) did not run successfully.
#9 20.78   │ exit code: 1
#9 20.78   ╰─> [22 lines of output]
#9 20.78       running bdist_wheel
#9 20.78       running build
#9 20.78       running build_py
#9 20.78       creating build/lib.linux-x86_64-cpython-315/typed_ast
#9 20.78       copying typed_ast/__init__.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 20.78       copying typed_ast/ast3.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 20.78       copying typed_ast/conversions.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 20.78       copying typed_ast/ast27.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 20.78       creating build/lib.linux-x86_64-cpython-315/typed_ast/tests
#9 20.78       copying ast3/tests/test_basics.py -> build/lib.linux-x86_64-cpython-315/typed_ast/tests
#9 20.78       running build_ext
#9 20.78       building '_ast27' extension
#9 20.78       gcc -fno-omit-frame-pointer -mno-omit-leaf-frame-pointer -fno-strict-overflow -Wsign-compare -DNDEBUG -g -O3 -Wall -fPIC -Iast27/Include -I/usr/local/include/python3.15 -c ast27/Custom/typed_ast.c -o build/temp.linux-x86_64-cpython-315/ast27/Custom/typed_ast.o
#9 20.78       In file included from /usr/local/include/python3.15/Python.h:69,
#9 20.78                        from ast27/Custom/typed_ast.c:1:
```
