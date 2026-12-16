"""Fail closed on changed fields. Compare an approved JSON subset with observed metadata."""
import json
import math
from pathlib import Path
import sys


def identity(estimator):
    cls = type(estimator)
    return cls.__module__ + "." + cls.__qualname__


def verify(expected, actual):
    if type(expected) is not dict or not expected or type(actual) is not dict:
        raise ValueError("Need a nonempty approved object and an observed object")

    def check(e, a, path):
        if type(e) is not type(a):
            raise ValueError(f"{path}: type mismatch")
        if isinstance(e, dict):
            if not e:
                raise ValueError(f"{path}: empty constraint")
            for k,v in e.items():
                if k not in a:
                    raise ValueError(f"{path}.{k}: missing")
                check(v, a[k], f"{path}.{k}")
        elif isinstance(e, list):
            if len(e)!=len(a):
                raise ValueError(f"{path}: length mismatch")
            for i,v in enumerate(e):
                check(v,a[i],f"{path}[{i}]")
        elif e!=a or (isinstance(e,float) and not math.isfinite(e)):
            raise ValueError(f"{path}: expected {e!r}, observed {a!r}")
    check(expected,actual,"run")


if __name__=="__main__":
    if len(sys.argv)!=3:
        sys.exit("Usage: verify_run.py approved.json observed.json")
    try:
        verify(*(json.loads(Path(p).read_text()) for p in sys.argv[1:]))
    except (ValueError, OSError) as exc:
        sys.exit(f"BLOCKED: {exc}")
    print("Approved fields matched")
