#!/usr/bin/env python
import sys
for line in sys.stdin:
    line = line.strip()
    parts = line.split('\t', 1)
    if len(parts) == 2:
        print(parts[1])