#!/usr/bin/env python
import sys
for line in sys.stdin:
    line = line.strip()
    parts = line.split(',')
    if len(parts) == 3:
        nom = parts[2]
        print("%s\t%s" % (nom, line))