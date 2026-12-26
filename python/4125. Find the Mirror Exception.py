class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for n in nums:
            rev=str(n)[::-1]
            if int(rev) not in nums:
                return int(rev[::-1])
        return -1
                
