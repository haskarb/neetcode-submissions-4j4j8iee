class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False

        h = {}
        for elem in s:
            if elem not in h:
                h[elem] =1
            else:
                h[elem]+=1

        for item in t:
            l = h.get(item, 0)
            if not l:
                return False
            h[item] -=1
        
        return True



                     




        