class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res += f"{len(s)}#{s}"

        return res

    def decode(self, s: str) -> List[str]:
        res = []

        start, stop = 0, 0
        while stop < len(s) - 1:
            while s[stop] != "#":
                stop += 1
            
            length = int(s[start:stop])
            start = stop + 1
            stop = start + length

            res.append(s[start:stop])
            start = stop

        return res