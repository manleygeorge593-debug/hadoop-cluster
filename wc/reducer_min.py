#!/usr/bin/env python3
import sys
minimum = None
for line in sys.stdin:
    line = line.strip()
    key, value = line.split('\t')
    value = float(value)
    if minimum is None or value < minimum:
        minimum = value
print("Minimum\t%.2f" % minimum)s