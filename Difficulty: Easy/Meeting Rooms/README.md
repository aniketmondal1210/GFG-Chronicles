# Can Attend All Meetings

## Problem Description

Given a 2D array `arr[][]` where `arr[i][0]` is the start time and `arr[i][1]` is the end time of the $i$-th meeting, determine whether a single person can attend **all** meetings without attending two overlapping meetings at the same time.

A meeting starting at `start` can follow a previous meeting ending at `prev_end` if and only if `start >= prev_end`.

---

## Examples

### Example 1
- **Input:** `arr[][] = [[1, 4], [10, 15], [7, 10]]`
- **Output:** `true`
- **Explanation:** Sorted by start time, the meetings are `[1, 4]`, `[7, 10]`, and `[10, 15]`. Since `7 >= 4` and `10 >= 10`, there are no conflicts and all meetings can be attended.

### Example 2
- **Input:** `arr[][] = [[2, 4], [9, 12], [6, 10]]`
- **Output:** `false`
- **Explanation:** Sorted by start time, the meetings are `[2, 4]`, `[6, 10]`, and `[9, 12]`. Meeting `[9, 12]` starts at `9 < 10`, overlapping with `[6, 10]`.

---

## Constraints

- $1 \le \text{arr.size()} \le 10^5$
- $0 \le \text{arr}[i][j] \le 2 \times 10^6$
- $\text{arr}[i].\text{size()} = 2$

---
