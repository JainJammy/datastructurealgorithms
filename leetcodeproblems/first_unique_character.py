from collections import defaultdict
class Solution:
    def first_unique_character(self,s):
        count=defaultdict(int)
        for c in s:
            count[c]+=1
        for i,c in enumerate(s):
            if count[c] == 1:
                return i
            