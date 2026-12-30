class Solution:
    def sumOfThree(self, num: int) -> list[int]:
        mod=num%3
        div=num//3
        if mod!=0:
            return []
        return [div-1,div,div+1]
