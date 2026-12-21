# Longest Consecutive Subsequence

## Problem Description

Given an array `arr[]` of non-negative integers, find the length of the longest subsequence such that the elements in the subsequence are **consecutive integers**, where the consecutive numbers can appear in **any order** in `arr[]`.

*(Duplicate values in `arr[]` count only once toward the length of a consecutive sequence.)*

---

## Examples

### Example 1
- **Input:** `arr[] = [2, 6, 1, 9, 4, 5, 3]`
- **Output:** `6`
- **Explanation:** The consecutive integers present are `1, 2, 3, 4, 5, 6`, giving a subsequence of length `6`.

### Example 2
- **Input:** `arr[] = [1, 9, 3, 10, 4, 20, 2]`
- **Output:** `4`
- **Explanation:** The consecutive integers `1, 2, 3, 4` form the longest consecutive subsequence of length `4`.

### Example 3
- **Input:** `arr[] = [15, 13, 12, 14, 11, 10, 9]`
- **Output:** `7`
- **Explanation:** The consecutive integers `9, 10, 11, 12, 13, 14, 15` form a subsequence of length `7`.

---

## Constraints

- $1 \le \text{arr.size()} \le 10^5$
- $0 \le \text{arr}[i] \le 10^5$

---
