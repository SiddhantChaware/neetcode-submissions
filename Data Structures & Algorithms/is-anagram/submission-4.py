class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sfreq = [0] * 26
        for i in range(len(s)):
            sfreq[ord(s[i]) - ord('a')]+= 1

        tfreq = [0] * 26
        for i in range(len(t)):
            tfreq[ord(t[i]) - ord('a')]+= 1
        
        for i in range(26):
            if sfreq[i] != tfreq[i]:
                return False
        
        return True