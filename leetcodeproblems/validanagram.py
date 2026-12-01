###valid anagram implementation
###s="anagram"
####t="nagram"
###approach 

from collections import Counter 
class Solution:
    def valid_anagram(self,s,t):
        s_dict={}
        t_dict={}
        for i in range(len(s)):
            s_dict[s[i]]=s_dict.get(s[i],0)+1
            t_dict[t[i]]=t_dict.get(t[i],0)+1
        return s_dict == t_dict


if __name__ == "__main__":
    obj=Solution()
    print(obj.valid_anagram("anagram","anagram"))