class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 

        s_mp = {}
        t_mp = {}

        for chr in s:
            s_mp[chr] = s_mp.get(chr, 0) + 1
        
        for chr in t:
            t_mp[chr] = t_mp.get(chr, 0) + 1
        
        return s_mp == t_mp
