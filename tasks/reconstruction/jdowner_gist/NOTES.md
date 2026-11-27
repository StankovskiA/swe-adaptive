# Valid Case: jdowner/gist

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.9 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.9

unknown — check log output above for details

```
except ChildProcessError:
                pass
    
            try:
                exception_name, hex_errno, err_msg = (
                        errpipe_data.split(b':', 2))
                # The encoding here should match the encoding
                # written in by the subprocess implementations
                # like _posixsubprocess
                err_msg = err_msg.decode()
            except ValueError:
                exception_name = b'SubprocessError'
                hex_errno = b'0'
                err_msg = 'Bad exception data from child: {!r}'.format(
                              bytes(errpipe_data))
            child_exception_type = getattr(
                    builtins, exception_name.decode('ascii'),
                    SubprocessError)
            if issubclass(child_exception_type, OSError) and hex_errno:
                errno_num = int(hex_errno, 16)
```

## Why 3.15 installation fails

```
#9 18.65   error: subprocess-exited-with-error
#9 18.65   
#9 18.65   × Building wheel for typed-ast (pyproject.toml) did not run successfully.
#9 18.65   │ exit code: 1
#9 18.65   ╰─> [19 lines of output]
#9 18.65       running bdist_wheel
#9 18.65       running build
#9 18.65       running build_py
#9 18.65       creating build/lib.linux-x86_64-cpython-315/typed_ast
#9 18.65       copying typed_ast/__init__.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 18.65       copying typed_ast/ast3.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 18.65       copying typed_ast/conversions.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 18.65       copying typed_ast/ast27.py -> build/lib.linux-x86_64-cpython-315/typed_ast
#9 18.65       creating build/lib.linux-x86_64-cpython-315/typed_ast/tests
#9 18.65       copying ast3/tests/test_basics.py -> build/lib.linux-x86_64-cpython-315/typed_ast/tests
#9 18.65       running build_ext
#9 18.65       building '_ast27' extension
#9 18.65       gcc -fno-omit-frame-pointer -mno-omit-leaf-frame-pointer -fno-strict-overflow -Wsign-compare -DNDEBUG -g -O3 -Wall -fPIC -Iast27/Include -I/usr/local/include/python3.15 -c ast27/Custom/typed_ast.c -o build/temp.linux-x86_64-cpython-315/ast27/Custom/typed_ast.o
#9 18.65       In file included from ast27/Custom/typed_ast.c:3:
#9 18.65       ast27/Custom/../Include/compile.h:5:10: fatal error: code.h: No such file or directory
```
