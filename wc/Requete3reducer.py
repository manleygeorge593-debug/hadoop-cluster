#!/usr/bin/env python3
import sys
current_id = None
nom = None
orders = []
for line in sys.stdin:
    line = line.strip()
    parts = line.split('\t')
    if len(parts) == 3:
        cid, type_, value = parts
        if current_id != cid:
            current_id = cid
            nom = None
            orders = []
        if type_ == 'C':
            nom = value
        elif type_ == 'O':
            orders.append(value)
        if nom and orders:
            for total in orders:
                print("%s\t%s" % (nom, total))
            orders = []