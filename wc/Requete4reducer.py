#!/usr/bin/env python3
import sys
current_id = None
nom = None
totals = []
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t')
    if len(parts) == 3:
        cid, type_, value = parts
        if current_id != cid:
            if current_id is not None and nom and totals:
                avg = sum(totals) / len(totals)
                print("%s\t%.2f" % (nom, avg))
            current_id = cid
            nom = None
            totals = []
        if type_ == 'C':
            nom = value
        elif type_ == 'O':
            try:
                totals.append(float(value))
            except ValueError:
                pass
if current_id is not None and nom and totals:
    avg = sum(totals) / len(totals)
    print("%s\t%.2f" % (nom, avg))