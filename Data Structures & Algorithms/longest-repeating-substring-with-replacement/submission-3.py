class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        freq = [0]*26
        maxfreq = 0
        left = 0
        for right in range(len(s)):
            rch = s[right]
            freq[ord(rch) - ord('A')] += 1
            if freq[ord(rch) - ord('A')] > maxfreq:
                maxfreq = freq[ord(rch) - ord('A')]
            while (right-left+1)-maxfreq > k:
                lch = s[left]
                freq[ord(lch) - ord('A')] -= 1
                left += 1
            
            res = max(res,(right-left+1))

        return res