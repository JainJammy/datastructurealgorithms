"""
Given an array of strings strs, group the anagrams together. You can return the answer in any order.

 

Example 1:

Input: strs = ["eat","tea","tan","ate","nat","bat"]

Output: [["bat"],["nat","tan"],["ate","eat","tea"]]


"""

from collections import defaultdict
class Solution:
    def group_anagram(self,strs):
        d=defaultdict(list)
        for s in strs:
            count=[0]*26
            for letter in s:
                count(ord(letter)-ord("a"))+=1
            d=tuple(count).append(s)
        return d.values()