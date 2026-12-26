#!/usr/bin/env python3
"""fretmm: distance from the nut to a guitar fret."""
import sys


def calc(scale_mm, fret):
    """fretmm takes scale_mm, fret."""
    return round(scale_mm*(1-2**(-fret/12)), 2)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: fretmm.py scale_mm fret")
    fretmm_in = [float(x) for x in sys.argv[1:]]
    print(calc(*fretmm_in), "mm from the nut")
