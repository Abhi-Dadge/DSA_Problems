class Solution(object):
    def kthDistinct(self, arr, k):
        res = []
        for s in arr:
            if arr.count(s)==1:
                res.append(s)
            
        if len(res)>=k:
            return res[k-1]
        
        return ""