# Pyalg

A paid mathematical computation library independently developed by the Leafuturaw team.

# How to use

Log in the official website via Gmail, make a payment to obtain a download license, then download and directly install it.

# Introduction

## Use

We suggest you code it like this:

```python
import pyalg as pa
```

## Part 0 - Warning

If you pass a float to any function in pyalg, an error will be reported: `LossAccuracyError`.

## Part 1 - Fraction

- Create: `a = pa.Frac(1, 3)`
- Turn into float: `print(float(a))`
- Basic operation: `+ - * / > < == >= <= !=`, etc.

Other forms:

Mixed number: `pa.mfrac(a, b, c)`: \(\frac{ac+b}{c}\)
Common frac: Use `pa.Frac` or `pa.frac(a, b)`: \(\frac{a}{b}\)