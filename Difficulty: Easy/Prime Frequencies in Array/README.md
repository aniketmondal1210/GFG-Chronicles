# Prime Frequency Elements With Minimum Frequency K

## Problem Description

Given an integer array `arr[]` and an integer `k`, return all distinct elements of `arr[]` in **ascending sorted order** whose occurrence count `freq` satisfies both conditions:
- `freq` is a **prime number** ($2, 3, 5, 7, 11, \dots$).
- `freq >= k`.

If no element satisfies both conditions, return an empty list/array.

---

## Examples

### Example 1
- **Input:** `arr[] = [11, 11, 11, 23, 11, 37, 51, 37, 37, 51, 51, 51, 51]`, `k = 2`
- **Output:** `[37, 51]`
- **Explanation:**
  - `11` appears `4` times (`4` is not prime).
  - `23` appears `1` time (`1` is not prime).
  - `37` appears `3` times (`3` is prime and `3 >= 2`).
  - `51` appears `5` times (`5` is prime and `5 >= 2`).
  - Sorted result: `[37, 51]`.

### Example 2
- **Input:** `arr[] = [11, 22, 33]`, `k = 1` (or `k = 2`)
- **Output:** `[]`
- **Explanation:** Each element appears `1` time, and `1` is not a prime number.

---

## Constraints

- $1 \le \text{arr.size()}, \text{arr}[i] \le 10^6$
- $1 \le k \le 100$

---
