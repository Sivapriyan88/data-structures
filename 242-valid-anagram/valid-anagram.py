class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lst=list(s)
        lst1=list(t)
        lst.sort()
        lst1.sort()
        return lst==lst1