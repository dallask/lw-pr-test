---
id: 1
type: story
title: "Show the cart total"
parent: epic-cart
covers: [E01-REQ-01, E01-REQ-02]
refined: true
hitl: false
risk: low
---

# Show the cart total

## Description

`shop.cart.cart_total(lines)` returns the cart total.

## Requirements

1. **E01-REQ-01 (P1):** `cart_total` returns the sum of `price * qty` over the lines; an empty cart totals 0.
2. **E01-REQ-02 (P2):** the total is rounded to cents.

## Verification

Verify: Unit tests in `tests/test_cart.py` show an empty cart totals 0 and lines are summed.
