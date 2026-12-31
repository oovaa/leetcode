class Solution:
    def isValid(self, s: str) -> bool:
        match = {"(": ")", "{": "}", "[": "]"}
        stack = []
        # i will loop through the string if the value in the keys i will append it if it is in the values i will pop up
        # the last appended key and they should match v = match[poped] or return false
        for p in s:
            if p in match:
                stack.append(p)
            else:
                if len(stack) == 0:
                    return False
                if match[stack.pop()] != p:
                    return False
        return True and len(stack) == 0


s = "([{}])"
s = "[(])"
s = "(("
s = "()[]{}"

s = "(("
print(Solution().isValid(s))
