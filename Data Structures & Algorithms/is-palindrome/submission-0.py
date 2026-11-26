class Solution:
    def isPalindrome(self, s: str) -> bool:
        alnum_string = ''.join(c for c in s if c.isalnum())

        l = 0
        r = len(alnum_string) - 1

        while l < r:
            if alnum_string[l].lower() != alnum_string[r].lower():
                return False
            l += 1
            r -= 1
        return True

        