#!/usr/bin/env python
"""reducer.py"""
from itertools import groupby
from operator import itemgetter
import sys

def read_mapper_output(file, separator='\t'):
    for line in file:
        yield line.rstrip().split(separator, 1)

def main(separator='\t'):
    data = read_mapper_output(sys.stdin, separator=separator)

    top_k = []
    K = 3

    for current_word, group in groupby(data, itemgetter(0)):
        try:
            total_count = sum(int(count) for current_word, count in group)
        except ValueError:
            continue

        top_k.append((current_word, total_count))
        top_k = sorted(top_k, key=lambda x: x[1], reverse=True)[:K]

    for word, count in top_k:
        print(f"{word}{separator}{count}")

if __name__ == "__main__":
    main()
