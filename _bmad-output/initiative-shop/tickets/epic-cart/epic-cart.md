---
type: epic
title: "The cart totals correctly"
parent: "initiative-shop"
covers: []
okrs: []
invariants: []
sources: []
companions: []
after: []
refined: true
risk: low
---

# The cart totals correctly

## Description

The cart shows the total of its lines, and applies discount codes.

## Requirements

- **E01-REQ-01 — Total:** The cart shall show the sum of price times quantity over its lines.
- **E01-REQ-02 — Cents:** The cart total shall be rounded to cents.
- **E01-REQ-03 — Discount:** WHEN the code SAVE10 is applied, the cart shall take 10% off the total.
- **E01-REQ-04 — Unknown code:** IF an unknown code is applied, THEN the cart shall raise an error naming the code.
