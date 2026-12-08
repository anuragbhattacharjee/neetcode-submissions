class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1

        while i <= j:
            while not s[i].isalnum():
                if i+1 >= len(s) or i == j:
                    break
                i += 1
            while not s[j].isalnum():
                if j-1 < 0 or j == i:
                    break
                j -= 1
            if i == j:
                return True
            if s[i].lower() != s[j].lower():
                return False

            i, j = i+1, j-1
        
        return True
