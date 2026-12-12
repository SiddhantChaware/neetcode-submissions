class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = {}
        for word in strs:
            ch = sorted(word)
            key =''.join(ch)

            if key not in mp:
                mp[key] = []

            mp[key].append(word)
        return list(mp.values())