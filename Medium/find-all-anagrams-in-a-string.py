# Problem: Find All Anagrams in a String
# Topics: Sliding Window
# Difficulty: Medium
# Evidence: Local tests passed
# Link: https://leetcode.com/problems/find-all-anagrams-in-a-string/

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        size = len(p)
        if size > len(s):
            return []
        need = [0] * 26
        window = [0] * 26
        for index in range(size):
            need[ord(p[index]) - 97] += 1
            window[ord(s[index]) - 97] += 1
        starts = [0] if need == window else []
        for index in range(size, len(s)):
            window[ord(s[index]) - 97] += 1
            window[ord(s[index - size]) - 97] -= 1
            if need == window:
                starts.append(index - size + 1)
        return starts
