# 986. Interval List Intersections

# The optimal approach is Two Pointers
# Complexity: Time : O(n+m) , Space : O(1)


class Solution:
    def intervalIntersection(self, firstList, secondList):
        i = j = 0
        result = []

        while i < len(firstList) and j < len(secondList):
            start = max(firstList[i][0], secondList[j][0])
            end = min(firstList[i][1], secondList[j][1])

            if start <= end:
                result.append([start, end])

            if firstList[i][1] < secondList[j][1]:
                i += 1
            else:
                j += 1

        return result

# Use two pointers to traverse two sorted interval lists. Calculate the intersection using the maximum starting point and minimum ending point. If start is less than or equal to end, an intersection exists; move the pointer whose interval ends first.