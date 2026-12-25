from typing import List


class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        return [(w) for w, j in enumerate(words) if j.find(x) != -1]


words = ["leet", "code"]
x = "e"


print(Solution().findWordsContaining(words, x))
