class Solution(object):
    def toggleLightBulbs(self, bulbs):
        
        res = []
        for i in bulbs:
            if i in res:
                res.remove(i)
            else:
                res.append(i)
        return sorted(res)