class Solution:
    def isPalindrome(self, s: str) -> bool:
        ss=""
        h=s.lower()
        for i in h:
            if i.isalnum():
                ss+=i
        if ss[::-1]==ss:
            return True
        else:
            return False