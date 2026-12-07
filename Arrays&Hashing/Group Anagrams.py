# Given an array of strings strs, group the anagrams together. You can return the answer in any order.

# Example 1:
# Input: strs = ["eat","tea","tan","ate","nat","bat"]
# Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

# Explanation:

#     There is no string in strs that can be rearranged to form "bat".
#     The strings "nat" and "tan" are anagrams as they can be rearranged to form each other.
#     The strings "ate", "eat", and "tea" are anagrams as they can be rearranged to form each other.

# Example 2:
# Input: strs = [""]
# Output: [[""]]

# Example 3:
# Input: strs = ["a"]
# Output: [["a"]]

# Constraints:

#     1 <= strs.length <= 104
#     0 <= strs[i].length <= 100
#     strs[i] consists of lowercase English letters.

# My self solution(used sorting and uased a hasmap with key a the sort value and valus as the orignal values of strings and retuned it back a a list ,complexity O(m*nlogn)

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map={}
        result=[]
        seen=set()
        for i in range(len(strs)):
            key="".join(sorted(strs[i]))
            if key in map:
                map[key].append(strs[i])
            else:
                map[key]=[strs[i]]
        
        for i in range(len(strs)):
            value="".join(sorted(strs[i]))
            if value not in seen:
                result.append(map["".join(sorted(strs[i]))])
            seen.add(value)
        return result

#Optimal solution(Using order lsit where we create  lsit of 26  lenghth initalized with zero and then increnmt the value of letter of  this list.Convert this list to a tupl and use it as a key value reducing the time complexity to O(n*m) )

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
       
        anagrammap={}
        for word in strs:
            count=[0]*26
            for letter in word:
                digit=ord(letter)-ord("a")
                count[digit]+=1
            if tuple(count) in anagrammap:
                anagrammap[tuple(count)].append(word)
            else:
                anagrammap[tuple(count)]=[word]
        return list(anagrammap.values())

