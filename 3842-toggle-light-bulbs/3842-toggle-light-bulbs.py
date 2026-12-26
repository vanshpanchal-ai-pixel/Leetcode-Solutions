class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        s = set()
        for bulb in bulbs:
            if bulb in s:
                s.remove(bulb)
            else :
                s.add(bulb)

        return sorted(s)