class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        s = list(s)
        nums = []
        for i in s:
            if i=='1' or i=='2' or i=='3' or i=='4' or i=='5' or i=='6' or i=='7' or i=='8' or i=='9' or i=='0':
                nums.append(int(i))
        ans = set(nums)
        ans = sorted(ans)
        if len(ans)<2:
            return -1
        return ans[-2]