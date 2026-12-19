class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen={}
        max_len=0
        i=0
        for j in range(len(s)):
            seen[s[j]]=seen.get(s[j],0)+1
            while seen[s[j]]>1:
                seen[s[i]]-=1
                i+=1
            max_len=max(max_len,j-i+1)
        return max_len
        