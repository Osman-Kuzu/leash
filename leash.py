"""leash

An agent should not get a shell and a wish. leash says allow or deny before anything runs.

Standard library only. Does not execute the command. No network calls.
"""
import re
import sys

_META = re.compile(r"[|&;<>`$\n]")
_ALLOW = (
    ("git status", "git read"),
    ("git diff", "git read"),
    ("git log", "git read"),
    ("git show", "git read"),
    ("git branch", "git read"),
    ("python -m unittest", "run unit tests"),
)


def decide(command):
    cmd = " ".join(command.strip().split())
    if not cmd:
        return False, "empty"
    if _META.search(cmd):
        return False, "shell metacharacters"
    lower = cmd.lower()
    for prefix, why in _ALLOW:
        if lower == prefix or lower.startswith(prefix + " "):
            return True, why
    return False, "not on the allow list"


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print('usage: python leash.py "git status"')
        return 0 if argv else 2
    ok, why = decide(" ".join(argv))
    print("allow" if ok else "deny")
    print(why)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
