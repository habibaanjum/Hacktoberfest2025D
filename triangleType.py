class Solution(object):
    def triangleType(self, nums):
        """
        :type nums: List[int]
        :rtype: str
        """
        a, b, c = sorted(nums)  # sort to simplify triangle inequality check
        
        # Check if it can form a triangle
        if a + b <= c:
            return "none"
        
        # Classify
        if a == b == c:
            return "equilateral"
        elif a == b or b == c or a == c:
            return "isosceles"
        else:
            return "scalene"
