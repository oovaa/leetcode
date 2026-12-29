class Solution:
    def removeStars(self, s: str) -> str:
        # stack approach
        stack = []
        i = 0
        while i < len(s):
            if s[i] == "*":
                stack.pop()
                i += 1
                continue
            stack.append(s[i])
            i += 1
        return "".join(stack)
        # # ok try 3 now we want to loop count the stars
        # i = 0
        # count = 0
        # while i < len(s):
        #     if count == 0 and s[i] != "*":
        #         i += 1
        #         continue
        #     if s[i] == "*":
        #         i += 1
        #         count += 1
        #         continue
        #     si = i - count * 2
        #     start: str = s[:si]
        #     end = s[i:]
        #     s = start + end
        #     i -= si
        #     count = 0
        #     print(i, s, start, end)
        # return s
        # if it is a start count up if not continue
        # when faced with non start remove it with the prev letters

        # # now i think i should loop, count how many stars, remove as much prev chars and stars in one go and then continue
        # i = 0
        # while i < len(s):
        #     stars = 0
        #     if s[i] == "*":
        #         stars += 1
        #         i += 1
        #         continue
        #
        #     if stars == 0:
        #         i += 1
        #         continue
        #
        #     stars *= 2
        #     first = s[0 : i - stars]
        #     end = s[i + 1 :]
        #     s = first + end
        #     i -= stars
        #     i += 1
        #     print(i, s, first, end, stars)
        # return s
        # # what i think that we should do a one loop and when we find a start we remove it with the prev char
        # while s.find("*") != -1:
        #     i = s.find("*")
        #     # print(s, i)
        #     s = s.replace(s[i - 1] + s[i], "")
        #     # print(s)
        #     i += 1
        # return s


s = "leet**cod*e"
# s = "erase*****"
print(Solution().removeStars(s))
