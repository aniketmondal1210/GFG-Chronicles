class Solution:
    def isKaprekar(self, n):
        # code here
        square = n * n
        square_str = str(square)
        for i in range(1, len(square_str)):
            left_part = square_str[:i]
            right_part = square_str[i:]
            if int(left_part) != 0 and int(right_part) != 0:
                if int(left_part) + int(right_part) == n:
                    return True
        return False
