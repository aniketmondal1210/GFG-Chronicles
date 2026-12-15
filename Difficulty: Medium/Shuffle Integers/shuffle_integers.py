class Solution:
    def shuffleArray(self, arr):
        """ code here """
        mid = len(arr) // 2
        first_half = arr[:mid]
        second_half = arr[mid:]
        for i in range(mid):
            arr[2 * i] = first_half[i]
            arr[2 * i + 1] = second_half[i]
