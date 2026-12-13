class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        sb = ""
        for i in range(len(s)):
            if not s[i].isalnum():
                continue

            sb += s[i]

        start = 0
        end = len(sb)-1
        while start < end:
            if sb[start] != sb[end]:
                return False
            start += 1
            end -= 1

        return True