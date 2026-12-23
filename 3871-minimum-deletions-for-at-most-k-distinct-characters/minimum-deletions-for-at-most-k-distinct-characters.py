class Solution(object):
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        values = sorted(freq.values())

        deletions = 0

        while len(values) > k:
            deletions += values.pop(0)

        return deletions