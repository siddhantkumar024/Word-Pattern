class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        
        d1={}
        d2={}
        stl=s.split()
        if len(pattern)!=len(stl):
            return False
        for i in range((len(pattern))):
            pon=pattern[i]
            son=stl[i]
            if pon in d1:
                if d1[pon]!=son:
                    return False
            else:
                d1[pon]=son
            if son in d2:
                if d2[son]!=pon:
                    return False
            else:
                d2[son]=pon
        return True


