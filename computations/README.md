# Exact computations

The script `transform.py` implements sparse multivariate integer polynomials. It expands the cleared transfer identity of Section 3 and the kernel factorization of Section 7 and compares every coefficient.

The script `finite.py` enumerates the original permutations by appending a value and scanning the prefix in reverse. A new forbidden pattern appears exactly when an earlier smaller value has two later values strictly between it and the appended value. This check goes through length 11. An independent container enumeration in the spirit of Albert et al., Section 5.2, computes 41 coefficients.

For the layer calculation, the algorithm uses the transformed recurrence from Section 3 after multiplication by (1-q)^2. Terms of w-degree below i+j+2 vanish in V[i,j], by induction from the forcing term and the three band polynomials. The origin row recovers H. Direct composition of the container counts with q/(1+q)^2 gives a comparison through q^40, and seven diagonal rows are also checked modulo two. The finite examples illustrate the proof and cannot establish nonexistence of recurrences.

From the repository root, use a regular Python interpreter with assertions enabled.

```sh
python -B scripts/check_computations.py
```

The script runs `finite.py` from this directory and compares its entire output with `expected.txt`.
