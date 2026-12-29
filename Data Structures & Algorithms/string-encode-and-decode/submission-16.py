class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr = ""

        for word in strs:
            encodedStr += (str(len(word)) + "#" + word)

        return encodedStr
            

    def decode(self, strs: str) -> List[str]:

        decodedStr = []
        num = ""
        i= 0

        while i < len(strs):
            if strs[i] == "#":
                decodedStr.append(strs[i+1: i + int(num)+1])
                i+=(int(num)+1)
                num = ""
            else:
                num += strs[i] 
                i+=1
        return decodedStr