#  Valid Anagram
# Solved

# Given two strings s and t, return true if t is an anagram of s, and false otherwise.
# Example 1:
# Input: s = "anagram", t = "nagaram"
# Output: true

# Example 2:
# Input: s = "rat", t = "car"
# Output: false
# Constraints:
#     1 <= s.length, t.length <= 5 * 104
#     s and t consist of lowercase English letters.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map={}
        if len(s)!=len(t):
            return False
        for i in s:
            map[i]=map.get(i,0)+1
        for j in t:
            if j not in map:
                return False
            map[j]=map.get(j)-1
        
        for i in s:
            if map[i]!=0:
                return False
        return True
