#!/usr/bin/env python3
import sys
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split(',')
    if len(parts) == 3:
        cid = parts[0].strip()
        nom = parts[2].strip()
        print("%s\tC\t%s" % (cid, nom))
    elif len(parts) == 2:
        cid = parts[0].strip()
        total = parts[1].strip()
        print("%s\tO\t%s" % (cid, total))