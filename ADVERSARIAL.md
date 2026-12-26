# Adversarial self-audit — #448
- Bit index floor(log2 d) via 31-clz(d); d<=5*10^7<2^26 so mask fits 32 bits.
- tau(m) fits uint16 (tau<=1536 in range).
- Ratio buckets are floor(10*tau^+/tau) capped at 10; bucket 10 is exactly tau^+=tau since tau^+<=tau.
- Negative control: checkpoint mean/count inconsistency rejected; small-bound direct enumeration anchors the sieve.
