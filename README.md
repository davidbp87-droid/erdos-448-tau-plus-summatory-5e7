# Erdős #448 — tau-plus summatory to 5*10^7

Finite partial result only. Erdős #448 asks whether tau^+(n)<epsilon*tau(n) for almost all n, where tau^+(n) counts dyadic intervals [2^k,2^{k+1}) containing a divisor of n; this is false (Erdős–Tenenbaum), tau^+/tau has a distribution function (Hall–Tenenbaum), and Ford determined the summatory order of tau^+. This package is not a solution
of the original problem and claims no prize.

## Result

Exact summatory of tau^+(n) for n<=5*10^7: sum=578668663, mean 11.57337326; sum of tau(n)=894098529 over the same range. Checkpoints at powers of ten in `table.csv` (mean tau^+ at 10^6 is 9.574965, at 10^7 is 10.765894). Maximum tau^+(n)=26 first at n=33554432=2^25. Full histogram in `hist.csv`; tau^+(n)=tau(n) (ratio bucket 1.0) for 26816812 values of n<=5*10^7 (`results.json`).

## Method

`solver.c` sieve: for each d, set bit floor(log2 d) in a 32-bit mask for every multiple m of d and increment tau(m); tau^+(m)=popcount(mask). Computation run under `nice -n 10`.

## Verification (adversarial)

`verify.py` direct divisor enumeration for n<=10000 against solver at same bound, known values tau^+(6)=3, tau^+(12)=4, checkpoint consistency. See `ADVERSARIAL.md`. Clean-copy `./run.sh` regenerates
the table, summary and verifier output.

## Novelty check (2026-12-25, dated search, not priority proof)

OEIS A397433 is associated with tau^+ in the Formal Conjectures file; its b-file range was not located in search, so no OEIS extension claim is made. No December-2026 Zenodo/DataCite record or Erdős Problem a Day submission for #448 located. Strict "untouched" does not hold; only the exact summatory/histogram is claimed.
