class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st = set()
        res = 0
        left = 0
        for right in range(len(s)):
            rch = s[right]
            while rch in st:
                lch = s[left]
                st.remove(lch)
                left += 1
            st.add(rch)
            res = max(res,right-left+1)
        return res
