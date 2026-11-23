# 207 – Course Schedule

# Optimal Approach: Topological Sorting (Kahn's Algorithm – BFS)
# Complexity: Time: O(V + E), Space: O(V + E)

from collections import deque

class Solution(object):
    def canFinish(self, numCourses, prerequisites):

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

        # Counts the number of completed courses
        completed = 0

        # Process courses using BFS
        while queue:

            # Remove a course from the queue
            course = queue.popleft()

            # Mark the course as completed
            completed += 1

            # Explore all courses dependent on this course
            for neighbor in graph[course]:

                # Remove the completed prerequisite
                indegree[neighbor] -= 1

                # If no prerequisites remain, add the course to queue
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Return True if all courses can be completed
        return completed == numCourses

# The core concept is to determine whether all courses can be completed using Topological Sorting (Kahn's Algorithm). Build a directed graph where each prerequisite points to the course that depends on it. Calculate the indegree (number of prerequisites) of every course. Add all courses with indegree zero to a queue because they have no prerequisites. Process them using BFS, reducing the indegree of their dependent courses. Whenever a course reaches indegree zero, add it to the queue. If all courses are completed, return True. Otherwise, a cycle exists in the graph, so return False.