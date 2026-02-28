#!/usr/bin/env python
import sys
current_month = None
current_count = 0
for line in sys.stdin:
    line = line.strip()
    month, count = line.split('\t', 1)
    try:
        count = int(count)
    except ValueError:
        continue
    if current_month == month:
        current_count += count
    else:
        if current_month is not None:
            print("%s\t%s" % (current_month, current_count))
        current_month = month
        current_count = count
if current_month is not None:
    print("%s\t%s" % (current_month, current_count))