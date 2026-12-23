class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        count_s={}
        count_p={}
        result=[]
        if len(p)>len(s):
            return result
        for j in range(len(p)):
            count_p[p[j]]=count_p.get(p[j],0)+1
        for i in range(len(p)):
            count_s[s[i]]=count_s.get(s[i],0)+1
        i=0
        j=len(p)
        while True:
            if count_s==count_p:
                result.append(i)
            if j==len(s):
                break
            count_s[s[i]]-=1
            if count_s[s[i]]==0:
                del count_s[s[i]]
            count_s[s[j]]=count_s.get(s[j],0)+1
            i+=1
            j+=1
        return result 
        
