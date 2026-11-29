class Solution:
    def shortestDistance(self, s: list[str], word1: str, word2: str) -> int:
        # code here
        i = -1
        j = -1
        mini = float('inf')
        for k in range(len(s)):
            if s[k] == word1:
                i = k
            elif s[k] == word2:
                j = k
            if i != -1 and j != -1:
                mini = min(mini, abs(i - j))
        return -1 if mini == float('inf') else mini
