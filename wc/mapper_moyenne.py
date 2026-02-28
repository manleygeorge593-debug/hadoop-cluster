#!/usr/bin/env python3
import sys
for line in sys.stdin:
    line = line.strip()
    if line:
        try:
            print("moyenne\t%s" % float(line))
        except ValueError:
            pass