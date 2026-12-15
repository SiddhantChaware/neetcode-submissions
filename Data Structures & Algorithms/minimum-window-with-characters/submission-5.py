class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""
        sfreq = [0] * 128
        tfreq = [0] * 128
        minlen = float('inf')
        startidx = 0
        recorded = 0
        for i in range(len(t)):
            ch = ord(t[i])
            if tfreq[ch] == 0:
                recorded += 1
            tfreq[ch] += 1

        formed = 0;
        left = 0
        for right in range(len(s)):
            rch = ord(s[right])
            sfreq[rch] += 1
            if sfreq[rch] == tfreq[rch]:
                formed += 1
            
            while formed == recorded:
                lch = ord(s[left])
                if sfreq[lch] == tfreq[lch]:
                    formed -= 1
                if (right-left+1) < minlen:
                    minlen = right-left+1
                    startidx = left

                sfreq[lch] -= 1
                left += 1
        if minlen == float('inf'):
            return ""
        return s[startidx : startidx+minlen]
