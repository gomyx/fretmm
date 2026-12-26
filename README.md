# fretmm

Clock page CLK2612260430A, published 2026-12-26 04:30 UTC.

The twelfth fret sits at exactly half the string, which makes a handy check on any layout.

Need the distance from the nut to a guitar fret? `fretmm.py` does that sum using nothing beyond a stock Python 3.

## Quick start

One call of `fretmm` looks like this:

```sh
python3 fretmm.py 628 7
```

`fretmm` prints:

```
208.86 mm from the nut
```

Pass scale_mm, fret, in that sequence, each as a number.

## Source

All of `fretmm.py`, ready to copy:

```python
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
```
## Behaviour

`fretmm` reads its arguments, prints one line and stops. Nothing is saved and no connection is made. A wrong argument count shows the usage text; a word where a number belongs raises ValueError.

## Examples

These figures came out of `fretmm.py` itself.

| scale_mm | fret | fretmm says |
|---|---|---|
| 432 | 1 | 24.25 mm from the nut |
| 432 | 3 | 68.73 mm from the nut |
| 432 | 5 | 108.37 mm from the nut |
| 432 | 7 | 143.67 mm from the nut |
| 432 | 12 | 216.0 mm from the nut |
| 432 | 19 | 287.84 mm from the nut |
| 610 | 1 | 34.24 mm from the nut |
| 610 | 3 | 97.05 mm from the nut |
| 610 | 5 | 153.02 mm from the nut |
| 610 | 7 | 202.87 mm from the nut |
| 610 | 12 | 305.0 mm from the nut |
| 610 | 19 | 406.44 mm from the nut |
| 628 | 1 | 35.25 mm from the nut |
| 628 | 3 | 99.92 mm from the nut |
| 628 | 5 | 157.53 mm from the nut |
| 628 | 7 | 208.86 mm from the nut |
| 628 | 12 | 314.0 mm from the nut |
| 628 | 19 | 418.43 mm from the nut |
| 648 | 1 | 36.37 mm from the nut |
| 648 | 3 | 103.1 mm from the nut |
| 648 | 5 | 162.55 mm from the nut |
| 648 | 7 | 215.51 mm from the nut |
| 648 | 12 | 324.0 mm from the nut |
| 648 | 19 | 431.76 mm from the nut |
| 864 | 1 | 48.49 mm from the nut |
| 864 | 3 | 137.47 mm from the nut |
| 864 | 5 | 216.73 mm from the nut |
| 864 | 7 | 287.35 mm from the nut |
| 864 | 12 | 432.0 mm from the nut |
| 864 | 19 | 575.67 mm from the nut |

## As a module

`calc` in `fretmm.py` returns the bare number, so other code can use it:

```python
>>> from fretmm import calc
>>> calc(628.0, 7.0)
208.86
```

## Notes

Equal temperament spacing is used, with no bridge compensation. Cut slots from one reference edge to avoid adding up small errors.

## Session transcript

Here is `fretmm` at a shell prompt, one call per grid row.

```console
$ python3 fretmm.py 432 1
24.25 mm from the nut
$ python3 fretmm.py 432 3
68.73 mm from the nut
$ python3 fretmm.py 432 5
108.37 mm from the nut
$ python3 fretmm.py 432 7
143.67 mm from the nut
$ python3 fretmm.py 432 12
216.0 mm from the nut
$ python3 fretmm.py 432 19
287.84 mm from the nut
$ python3 fretmm.py 610 1
34.24 mm from the nut
$ python3 fretmm.py 610 3
97.05 mm from the nut
$ python3 fretmm.py 610 5
153.02 mm from the nut
$ python3 fretmm.py 610 7
202.87 mm from the nut
$ python3 fretmm.py 610 12
305.0 mm from the nut
$ python3 fretmm.py 610 19
406.44 mm from the nut
$ python3 fretmm.py 628 1
35.25 mm from the nut
$ python3 fretmm.py 628 3
99.92 mm from the nut
$ python3 fretmm.py 628 5
157.53 mm from the nut
$ python3 fretmm.py 628 7
208.86 mm from the nut
$ python3 fretmm.py 628 12
314.0 mm from the nut
$ python3 fretmm.py 628 19
418.43 mm from the nut
$ python3 fretmm.py 648 1
36.37 mm from the nut
$ python3 fretmm.py 648 3
103.1 mm from the nut
$ python3 fretmm.py 648 5
162.55 mm from the nut
$ python3 fretmm.py 648 7
215.51 mm from the nut
$ python3 fretmm.py 648 12
324.0 mm from the nut
$ python3 fretmm.py 648 19
431.76 mm from the nut
$ python3 fretmm.py 864 1
48.49 mm from the nut
$ python3 fretmm.py 864 3
137.47 mm from the nut
$ python3 fretmm.py 864 5
216.73 mm from the nut
$ python3 fretmm.py 864 7
287.35 mm from the nut
$ python3 fretmm.py 864 12
432.0 mm from the nut
$ python3 fretmm.py 864 19
575.67 mm from the nut
```

