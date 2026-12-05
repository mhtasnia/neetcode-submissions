class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_occurance = {}
        t_occurance = {}
        for i in s:
            if i in s_occurance:
                s_occurance[i] += 1
            else:
                s_occurance[i] = 1

        for i in t:
            if i in  t_occurance:
                t_occurance[i] += 1
            else:
                t_occurance[i] = 1
        
        return s_occurance == t_occurance
        