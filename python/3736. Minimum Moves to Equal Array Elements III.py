class Solution:
    def minMoves(self, nums: List[int]) -> int:
        res=0
        max_val=max(nums)
        for n in nums:
            res+=(max_val-n)
        return res
