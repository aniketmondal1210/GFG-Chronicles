# Shuffle Array In-Place

## Problem Description

Given an even-length array `arr[]` of `n` elements arranged as $[a_1, a_2, \dots, a_{n/2}, b_1, b_2, \dots, b_{n/2}]$, rearrange the elements **in place** to $[a_1, b_1, a_2, b_2, \dots, a_{n/2}, b_{n/2}]$ using $\mathcal{O}(1)$ extra space.

---

## Examples

### Example 1
- **Input:** `arr[] = [1, 2, 9, 15]`
- **Output:** `[1, 9, 2, 15]`
- **Explanation:** Here $a_1 = 1, a_2 = 2$ and $b_1 = 9, b_2 = 15$, yielding `[1, 9, 2, 15]`.

### Example 2
- **Input:** `arr[] = [1, 2, 3, 4, 5, 6]`
- **Output:** `[1, 4, 2, 5, 3, 6]`
- **Explanation:** Here $a_1 = 1, a_2 = 2, a_3 = 3$ and $b_1 = 4, b_2 = 5, b_3 = 6$, yielding `[1, 4, 2, 5, 3, 6]`.

---

## Constraints

- $1 \le \text{arr.size()} \le 10^5$ ($n$ is always even)
- $1 \le \text{arr}[i] \le 10^3$

---
