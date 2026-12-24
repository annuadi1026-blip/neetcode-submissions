class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        freq={}

        for i in strs:
            w = ""
            for j in range(len(i)):
                w+=i[j]

                if w in freq:
                    freq[w]+=1
                else:
                    freq[w]=1
            ans=""
        for k,v in freq.items():
            if v==len(strs):
                if len(k)>len(ans):
                    ans=k
            
        return ans





        