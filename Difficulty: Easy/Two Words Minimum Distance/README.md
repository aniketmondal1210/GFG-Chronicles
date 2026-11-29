# Minimum Distance Between Two Words

## Problem Description

Given a list of words `s` and two words `word1` and `word2`, find the minimum absolute index difference `|i - j|` between any occurrence of `word1` at index `i` and any occurrence of `word2` at index `j`.

- `word1` and `word2` may appear multiple times in `s` (or be equal).
- If either `word1` or `word2` does not appear in `s`, return `-1`.

---

## Examples

### Example 1
- **Input:** `s = ["the", "quick", "brown", "fox", "quick"]`, `word1 = "the"`, `word2 = "fox"`
- **Output:** `3`
- **Explanation:** `"the"` appears at index `0` and `"fox"` appears at index `3`, giving `|3 - 0| = 3`.

### Example 2
- **Input:** `s = ["geeks", "for", "geeks", "contribute", "practice"]`, `word1 = "geeks"`, `word2 = "practice"`
- **Output:** `2`
- **Explanation:** `"geeks"` appears at indices `0` and `2`, while `"practice"` appears at index `4`. The closest pair is at indices `2` and `4`, giving `|4 - 2| = 2`.

### Example 3
- **Input:** `s = ["geeks", "for", "geeks", "contribute", "practice"]`, `word1 = "hello"`, `word2 = "practice"`
- **Output:** `-1`
- **Explanation:** `"hello"` does not exist in `s`, so return `-1`.

---

## Constraints

- $1 \le \vert{}s\vert{} \le 10^5$
- $1 \le \vert{}s[i]\vert{}, \text{word1.size()}, \text{word2.size()} \le 100$
- Sum of lengths of all words in `s` $\le 10^5$

---
