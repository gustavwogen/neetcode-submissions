class Solution:

    SEPARATOR = "#"

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            encoded.append(f"{len(s)}{self.SEPARATOR}{s}")
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        decoded = []
        while s:
            length, s = s.split(self.SEPARATOR, 1)
            decoded.append(s[: int(length)])
            s = s[int(length) :]
        return decoded
