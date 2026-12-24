class Solution:
    def climbStairs(self, n: int) -> int:
        one = 1
        two = 1
        index = 2
        while index <= n:
            temp = one
            one = one + two
            two = temp
            index += 1
        return one