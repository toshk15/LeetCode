class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack=[]
        for c in s:
            res=[]
            if c==")":
                while stack and stack[-1]!="(":
                    res.append(stack.pop())
                stack.pop()
                stack+=res
            else:
                stack.append(c)
        return "".join(stack)
