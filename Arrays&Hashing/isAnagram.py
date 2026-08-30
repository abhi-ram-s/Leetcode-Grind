# Given two strings s and t, return true if t is an of s, and false otherwise.

# Example 1:

# Input: s = "anagram", t = "nagaram"

# Output: true

# Example 2:

# Input: s = "rat", t = "car"

# Output: false

 

# Constraints:

#     1 <= s.length, t.length <= 5 * 104
#     s and t consist of lowercase English letters.

#Explanations:
#Approach1: chnage the string toa list and sort it and equate it:Time complexity O(nlogn) bcs of sorting space complexity o(n)

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        left=[]
        right=[]
        for i in s:
            left.append(i)
        for j in t:
            right.append(j)
        
        left.sort()
        right.sort()

        if left==right:
            return True
        return False
        
#Approach 2:Use two hashmaps and store the frequency of worss inside each hashmap and iterate over  the two hasmaps and find if both are equal.then return true

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s)!=len(t):
            return False

        map1={}
        map2={}

        for i in range(len(s)):
            #USe .get method to simplify below logic(map1.get(s[i],0))
            if s[i] in map1:
                map1[s[i]]=1+map1[s[i]]
            else:
                map1[s[i]]=1
        
        for j in range(len(t)):
            if t[j] in map2:
                map2[t[j]]=1+map2[t[j]]
            else:
                map2[t[j]]=1
        
        if map1 == map2:
            return True 
        else :
            return False
        
#approach 3:Use a single hash map and solve this problem by adding balues in first string iteration and reducing the values in seconds string iteration id the map is empty at the end then it is true else false

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = {}

        for i in range(len(s)):
            char_s = s[i]
            char_t = t[i]

            # 1. Process character from s (Add 1)
            if char_s in counts:
                counts[char_s] += 1
            else:
                counts[char_s] = 1

            # 2. Process character from t (Subtract 1)
            if char_t in counts:
                counts[char_t] -= 1
            else:
                counts[char_t] = -1  # Initialize at -1 since we are subtracting

        # 3. Check if all counts balance out to exactly 0
        for val in counts.values():
            if val != 0:
                return False
                
        return True      
        
