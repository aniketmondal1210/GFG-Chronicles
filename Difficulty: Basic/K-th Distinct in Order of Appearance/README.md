# Kth Distinct Element in an Array

## Problem Description

Given an integer array `arr[]` and a positive integer `k`, find the `k`-th **distinct** element in `arr[]` in order of appearance, where a distinct element is defined here as an element that appears **strictly once** (`frequency == 1`) across the entire array.

Return the `k`-th such element if at least `k` elements appear once; otherwise, return `-1`.

---

## Examples

### Example 1
- **Input:** `arr[] = [1, 2, 1, 3, 4, 2]`, `k = 2`
- **Output:** `4`
- **Explanation:** Elements appearing exactly once in order are `3` and `4`. The `2`-nd one is `4`.

### Example 2
- **Input:** `arr[] = [5, 1, 2, 5, 3, 2, 4]`, `k = 3`
- **Output:** `4`
- **Explanation:** Elements appearing once in order are `1`, `3`, and `4`. The `3`-rd one is `4`.

---

## Constraints

- $1 \le \text{arr.size()} \le 10^5$
- $1 \le \text{arr}[i] \le 10^6$
- $1 \le k \le \text{arr.size()}$

---
