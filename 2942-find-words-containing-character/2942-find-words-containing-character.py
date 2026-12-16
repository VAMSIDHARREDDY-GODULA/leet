class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        b = []
        for i, j in enumerate(words):
            if x in j: b.append(i)
        return b