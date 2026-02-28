#!/usr/bin/env python3
import sys
values = []
for line in sys.stdin:
    line = line.strip()
    key, value = line.split('\t')
    values.append(float(value))
values.sort()
n = len(values)
if n % 2 == 0:
    mediane = (values[n//2 - 1] + values[n//2]) / 2
else:
    mediane = values[n//2]
print("Mediane\t%.2f" % mediane)ss