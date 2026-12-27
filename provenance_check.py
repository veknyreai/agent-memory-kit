#!/usr/bin/env python3
"""Stub: verify summary claims cite source lines like [src:file.md#L12]."""
import re,sys,pathlib
def check(root):
    bad=[]
    for p in pathlib.Path(root).rglob("*.md"):
        for i,line in enumerate(p.read_text(errors="ignore").splitlines(),1):
            for m in re.finditer(r"\[src:([^\]#]+)#L(\d+)\]",line):
                f=pathlib.Path(root)/m.group(1)
                if not f.exists() or int(m.group(2))>len(f.read_text(errors="ignore").splitlines()):
                    bad.append(f"{p}:{i} broken {m.group(0)}")
    return bad
if __name__=="__main__":
    bad=check(sys.argv[1] if len(sys.argv)>1 else "examples")
    print("\n".join(bad) if bad else "provenance OK"); sys.exit(1 if bad else 0)
