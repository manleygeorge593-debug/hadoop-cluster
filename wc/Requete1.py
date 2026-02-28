#!/usr/bin/env python
import sys
for line in sys.stdin:
    line = line.strip()
    parts = line.split(',')
    if len(parts) == 3:
        start_date = parts[1]
        month = start_date.split('/')[1] if '/' in start_date else start_date[5:7]
        print("%s\t1" % month)