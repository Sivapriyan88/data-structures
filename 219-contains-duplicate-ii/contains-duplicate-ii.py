class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        n=len(nums)
        seen={}
        for i in range(n):
            if nums[i] in seen:
                if abs(i-seen[nums[i]])<=k:
                    return True
            seen[nums[i]]=i
        return False
