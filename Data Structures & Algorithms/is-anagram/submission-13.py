class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictA = {}

        for i in range(len(s)):
            if s[i] in dictA:
                dictA[s[i]] += 1
            else:
                dictA[s[i]] = 1

        dictB = {}

        for i in range(len(t)):
            if t[i] in dictB:
                dictB[t[i]] += 1
            else:
                dictB[t[i]] = 1

        if dictA == dictB :
            return True
        else:
            return False