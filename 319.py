# 1396: Design Underground System

# Optimal Approach: HashMap
# Complexity: Time: O(1) average for all operations,
# Space: O(P + R), where P = active passengers,
# R = unique routes.

class UndergroundSystem:

    def __init__(self):
        self.check_in = {}
        self.trips = {}

    def checkIn(self, id, stationName, t):
        self.check_in[id] = (stationName, t)

    def checkOut(self, id, stationName, t):
        start, start_time = self.check_in.pop(id)

        route = (start, stationName)
        duration = t - start_time

        if route not in self.trips:
            self.trips[route] = [0, 0]

        self.trips[route][0] += duration
        self.trips[route][1] += 1

    def getAverageTime(self, startStation, endStation):
        total, count = self.trips[(startStation, endStation)]

        return total / count

# Core Concept: Two HashMaps are used to manage passenger check-ins and journey statistics. The first stores passenger IDs with their starting stations and times. The second stores total travel time and number of trips for each route. Average travel time is calculated by dividing total time by the number of trips.