#!/usr/bin/env python3
import sys
for line in sys.stdin:
    line = line.strip()
    parts = line.split(',')
    if len(parts) == 3:
        cid, start_date, nom = parts
        print("%s\tC\t%s" % (cid, nom))
    elif len(parts) == 2:
        cid, total = parts
        print("%s\tO\t%s" % (cid, total))