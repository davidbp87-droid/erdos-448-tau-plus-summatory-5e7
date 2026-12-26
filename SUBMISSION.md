# Submission — Erdős Problem #448 (finite exact result)

- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-25
- Publish consent: yes
- Repository: https://github.com/davidbp87-droid/erdos-448-tau-plus-summatory-5e7
- AI disclosure: prepared with Muse Spark 1.3. David Balsa did not
  personally check this work. It has not been peer reviewed.

## Claim

Finite partial result only — not a solution of #448 and no prize claim.

Sum_{n<=5*10^7} tau^+(n)=578668663 (mean 11.57337326), sum tau=894098529, max tau^+=26 at 2^25, histogram included.

## How to check

    ./run.sh          # regenerate table + summary + verifier
    python3 verify.py # independent check + negative control

Novelty check 2026-12-25: OEIS A397433 is associated with tau^+ in the Formal Conjectures file; its b-file range was not located in search, so no OEIS extension claim is made. No December-2026 Zenodo/DataCite record or Erdős Problem a Day submission for #448 located. Strict "untouched" does not hold; only the exact summatory/histogram is claimed.
