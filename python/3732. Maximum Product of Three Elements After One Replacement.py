class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        a=nums[0]
        b=nums[1]
        c=nums[-2]
        d=nums[-1]
        m=10**5
        return max(a*b*m,c*d*m,a*d*-m)
