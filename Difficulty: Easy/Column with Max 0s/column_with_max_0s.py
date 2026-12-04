import numpy as np
class Solution:
    def maxZeros(self, arr: list[list[int]]) -> int:
        # code here
        mat = np.array(arr)
        zero_counts = np.sum(mat == 0, axis=0)
        max_zeros = np.max(zero_counts)
        if max_zeros == 0:
            return -1
        return int(np.argmax(zero_counts))
