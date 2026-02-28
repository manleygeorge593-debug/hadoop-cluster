#!/usr/bin/env python3
import sys
maximum = None
for line in sys.stdin:
    line = line.strip()
    key, value = line.split('\t')
    value = float(value)
    if maximum is None or value > maximum:
        maximum = value
print("Maximum\t%.2f" % maximum)