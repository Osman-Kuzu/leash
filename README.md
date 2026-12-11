# leash

A shell in front of an agent is a wish. leash says allow or deny first, and does not run the command.

```
python leash.py "git status"
```

```
allow
git read
```

```
python leash.py "git status | rm -rf x"
```

```
deny
shell metacharacters
```

Allowed, and only these: `git status`, `git diff`, `git log`, `git show`, `git branch`, and `python -m unittest`. Extra arguments after those prefixes are fine. A pipe, a semicolon, a redirect, a backtick, or a `$` is a deny. `git push` is a deny. Anything else is a deny.

Exit code is `0` on allow and `1` on deny. Nothing is executed.

```
python -m unittest test_leash.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a policy file in the working directory, and allowing `python file.py` only when that file is inside the working directory.
