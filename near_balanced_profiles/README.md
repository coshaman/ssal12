# Near-balanced permutation profiles

This package audits the signed-grid construction in the accompanying
manuscript. Run:

```text
python -m unittest near_balanced_profiles.test_verify -v
python -m near_balanced_profiles.audit
```

The verifier constructs the permutation from the two total orders, rather
than importing a proof-specific counting routine. It reports separate
defect-0, defect-1, and defect-at-least-2 profiles and runs adversarial
mutation checks.
