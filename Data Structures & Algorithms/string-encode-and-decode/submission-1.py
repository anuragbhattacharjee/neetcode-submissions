class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []

        for w in strs:
            encoded.append(str(len(w)) + "#" + w)
        
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        words = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1
            
            l = int(s[i:j])

            words.append(s[j+1 : j+1+l])

            i = j + 1 + l

        return words
