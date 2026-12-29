# Goldbach Conjecture Explorer

A Python command-line tool that finds every pair of primes adding up to a given even number.

## Why I built this

This project was inspired by the Veritasium's video on the still unproven mathematical problem. This was for personal practice on implementing simple maths to code.

## About the conjecture

This involves strong goldbachs conjecture only. 
Every even number greater than 2 is the sum of two primes (e.g. 28 = 5 + 23 = 11 + 17). Proposed in 1742, still unproven. This tool doesn't prove it, it lets you explore it for any number you choose.

## How it works

1. A Sieve of Eratosthenes builds a set of all primes up to `n`.
2. For each `a` from 2 to `n / 2`, it checks whether both `a` and `n - a` are in the set.
3. Every match is a valid pair.

## Usage

Requires Python 3.6+, no external libraries.

```
python goldbach.py <even number>
```

Example:

```
python goldbach.py 28
```

```
Goldbach pairs for 28:
  5 + 23 = 28
  11 + 17 = 28
Found 2 pair(s).
```

Invalid input shows an error instead of crashing:

```
python goldbach.py 7
Error: n must be an even number greater than 2
```

## Limitations

- Even numbers greater than 2 only (strong Goldbach conjecture).
- Memory use grows with `n`, so very large numbers may be slow or fail.



## Challenges

All the functions were written from a personal understanding the concept, might vary from the existing solutions.

