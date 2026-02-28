#!/usr/bin/env python3
import sys
import math
values = []
for line in sys.stdin:
    line = line.strip()
    key, value = line.split('\t')
    values.append(float(value))
n = len(values)
if n > 0:
    mean = sum(values) / n
    variance = sum((x - mean) ** 2 for x in values) / n
    print("Ecarttype\t%.2f" % math.sqrt(variance))