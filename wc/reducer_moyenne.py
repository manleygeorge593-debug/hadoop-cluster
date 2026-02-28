#!/usr/bin/env python3
import sys
total = 0
count = 0
for line in sys.stdin:
    line = line.strip()
    key, value = line.split('\t')
    total += float(value)
    count += 1
if count > 0:
    print("Moyenne\t%.2f" % (total / count))