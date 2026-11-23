# 841 – Keys and Rooms

# Optimal Approach: Depth-First Search (DFS) – Graph Traversal
# Complexity: Time: O(V + E), Space: O(V)

class Solution(object):
    def canVisitAllRooms(self, rooms):

        # Get the total number of rooms
        n = len(rooms)

        # Stores the rooms that have been visited
        visited = set()

        # DFS function to explore accessible rooms
        def dfs(room):

            # Mark the current room as visited
            visited.add(room)

            # Traverse all keys available in the current room
            for key in rooms[room]:

                # Check if the room has not been visited
                if key not in visited:

                    # Use the key to visit the next room
                    dfs(key)

        # Start DFS from room 0
        dfs(0)

        # Check if all rooms have been visited
        return len(visited) == n

# The core concept is to determine whether all rooms can be visited starting from room 0. Each room contains keys that allow access to other rooms. Use DFS to explore all accessible rooms. Start from room 0, mark it as visited, and traverse all keys available in that room. If a key leads to an unvisited room, recursively visit that room. Continue until no more rooms can be explored. Finally, compare the number of visited rooms with the total number of rooms. If both are equal, return True; otherwise, return False.