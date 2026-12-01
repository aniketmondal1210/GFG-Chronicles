# Reverse of Every Substring Present in String

## Problem Description

Given a string `s`, determine whether the reverse of **every** non-empty substring of `s` is also present as a substring anywhere inside `s`.

Return `true` if every substring's reverse exists in `s`, and `false` otherwise.

---

## Examples

### Example 1
- **Input:** `s = "ab"`
- **Output:** `false`
- **Explanation:** The substrings of `"ab"` are `"a"`, `"b"`, and `"ab"`. The reverse of `"a"` is `"a"` (present), `"b"` is `"b"` (present), but the reverse of `"ab"` is `"ba"`, which does not appear in `"ab"`.

### Example 2
- **Input:** `s = "aba"`
- **Output:** `true`
- **Explanation:** Every substring (`"a"`, `"b"`, `"ab"`, `"ba"`, `"aba"`) has its reverse present inside `"aba"`.

### Example 3
- **Input:** `s = "abc"`
- **Output:** `false`
- **Explanation:** The reverse of `"abc"` is `"cba"`, which is not a substring of `"abc"`.

---

## Constraints

- $1 \le \vert{}s\vert{} \le 2 \times 10^5$
- `s` consists only of English alphabets (`'a'`–`'z'`, `'A'`–`'Z'`).

---
