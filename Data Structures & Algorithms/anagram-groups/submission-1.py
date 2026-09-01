class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sd = defaultdict(list)
        for wrd in strs:
            s = "".join(sorted(wrd))
            sd[s].append(wrd)
        return list(sd.values())