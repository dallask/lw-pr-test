---
id: 2
type: story
title: "Apply a discount code"
parent: epic-cart
covers: [E01-REQ-03, E01-REQ-04]
refined: true
hitl: false
risk: low
---

# Apply a discount code

## Description

`shop.cart.apply_code(total, code)` applies a discount code to a cart total.

## Requirements

1. **E01-REQ-03 (P0):** `apply_code(total, "SAVE10")` returns the total less 10%, rounded to cents.
2. **E01-REQ-04 (P0):** `apply_code(total, code)` with an unknown code raises `ValueError` whose message names the code.

## Verification

Verify: Unit tests show SAVE10 takes 10% off and an unknown code raises an error naming it.
