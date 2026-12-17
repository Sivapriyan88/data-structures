class Solution:
    def isPalindrome(self, s: str) -> bool:
        ss=""
        h=s.lower()
        for i in h:
            if i.isalnum():
                ss+=i
        return ss[::-1]==ss