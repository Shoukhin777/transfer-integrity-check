# Created and owned by Shoukhin.
"""Compare regular files using bounded-memory SHA-256."""
import argparse
import hashlib
import json
import os
import stat

def fingerprint(path, chunk_size=1024*1024):
    if type(chunk_size) is not int or not 1 <= chunk_size <= 16*1024*1024:
        raise ValueError("invalid chunk size")
    if not stat.S_ISREG(os.stat(path).st_mode):
        raise ValueError("regular files required")
    h = hashlib.sha256()
    size = 0
    with open(path,"rb") as f:
        before = os.fstat(f.fileno())
        if not stat.S_ISREG(before.st_mode):
            raise ValueError("regular files required")
        while True:
            block=f.read(chunk_size)
            if not block: break
            h.update(block)
            size += len(block)
        after=os.fstat(f.fileno())
        if size != before.st_size or (before.st_size,before.st_mtime_ns,before.st_ctime_ns)!=(after.st_size,after.st_mtime_ns,after.st_ctime_ns):
            raise ValueError("file changed during read")
    return {"bytes":size,"sha256":h.hexdigest()}

def compare(first,second):
    a,b=fingerprint(first),fingerprint(second)
    return {"first":a,"second":b,"match":a==b}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("first")
    p.add_argument("second")
    a=p.parse_args()
    try:
        result=compare(a.first,a.second)
    except (OSError,ValueError):
        p.error("cannot compare files")
    print(json.dumps(result,indent=2))
    return 0 if result["match"] else 1

if __name__=="__main__":
    raise SystemExit(main())
