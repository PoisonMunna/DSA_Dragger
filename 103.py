# 853. Car Fleet 

# Time Complexity: O(n log n), Space Complexity: O(n)
# The optimal approach is stack approach

class Solution(object):
    def carFleet(self, target, position, speed):
        cars = sorted(zip(position, speed), reverse=True)

        fleets = 0
        last_time = 0

        for pos, spd in cars:
            time = float(target - pos) / spd

            if time > last_time:
                fleets += 1
                last_time = time

        return fleets

# The core concept of (Car Fleet) is to sort cars by their position from closest to the target to farthest, then compare their time to reach the target. If a car behind takes less than or equal to the time of the fleet ahead, it catches that fleet; if it takes more time, it cannot catch it and forms a new fleet. The key idea is sorting + arrival-time comparison (greedy).