# Transcript: how this was built

Built 2026-12-11 with an AI coding assistant (Muse), directed and reviewed by the entrant.

1. Read the bounty: exact 0/1 knapsack, fastest correct solver. Input is T cases; each case gives N W followed by N weight-value lines; print the maximum value per case.
2. No single algorithm wins every instance shape, so the solver picks by shape:
   - Capacity DP when W is the cheaper dimension.
   - Value DP (minimum weight per value) when total value is cheaper.
   - Meet-in-the-middle with dominated-state pruning for N up to 42 when both dimensions are large.
   - Branch and bound otherwise: ratio order, greedy lower bound, fractional (LP) upper bound.
3. Edge cases handled explicitly: zero-weight positive-value items are always taken, items heavier than W or with non-positive value are dropped, empty cases print 0.
4. Verified against brute-force enumeration on 60 random small cases, all matching; the classic sample outputs 220.
5. Pure standard-library Python, reads stdin once as bytes, no dependencies.
