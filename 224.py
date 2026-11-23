# 210 – Course Schedule II

# Optimal Approach: Topological Sorting (Kahn's Algorithm – BFS)
# Complexity: Time: O(V + E), Space: O(V + E)

from collections import deque

class Solution(object):
    def findOrder(self, numCourses, prerequisites):

        # Stores the number of prerequisites for each course
        indegree = [0] * numCourses

        # Stores the directed graph using an adjacency list
        graph = [[] for _ in range(numCourses)]

        # Build the graph from prerequisite pairs
        for course, pre in prerequisites:

            # Add an edge from prerequisite to course
            graph[pre].append(course)

            # Increase the indegree of the course
            indegree[course] += 1

        # Queue stores courses with no prerequisites
        queue = deque()

        # Find all courses with indegree zero
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        # Stores the valid course completion order
        result = []

        # Process courses using BFS
        while queue:

            # Remove a course from the queue
            course = queue.popleft()

            # Add the course to the result
            result.append(course)

            # Explore all dependent courses
            for neighbor in graph[course]:

                # Remove the completed prerequisite
                indegree[neighbor] -= 1

                # If no prerequisites remain, add to queue
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Check if all courses can be completed
        if len(result) == numCourses:

            # Return the valid course order
            return result

        # Return empty list if a cycle exists
        return []
    
# The core concept is to find a valid order in which all courses can be completed using Topological Sorting (Kahn's Algorithm). Build a directed graph where each prerequisite points to the course that depends on it. Calculate the indegree of every course and add all courses with indegree zero to a queue. Process these courses using BFS, adding each completed course to the result and reducing the indegree of its dependent courses. Whenever a course reaches indegree zero, add it to the queue. Finally, if the result contains all courses, return the order. Otherwise, a cycle exists in the graph, so return an empty list.