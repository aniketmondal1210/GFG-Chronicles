class Solution:
    def isValidPassword(self, s: str) -> bool:
        # code here
        has_lower = False
        has_upper = False
        has_digit = False
        has_special = False

        for char in s:
            if 'a' <= char <= 'z':
                has_lower = True
            elif 'A' <= char <= 'Z':
                has_upper = True
            elif '0' <= char <= '9':
                has_digit = True
            elif char in '$#@':
                has_special = True
            
            if has_lower and has_upper and has_digit and has_special:
                return True
        return False
