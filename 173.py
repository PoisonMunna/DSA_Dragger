# 297. Serialize and Deserialize Binary Tree

# The optimal approach is DFS + Preorder Traversal
# Complexity: Time: O(N), space: O(H) where H is recursion stack space.

class Codec:

    def serialize(self, root):
        values = []

        def dfs(node):
            if not node:
                # Preserve the position of missing children.
                values.append("N")
                return

            # Preorder: Root -> Left -> Right.
            values.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)

        return ",".join(values)

    def deserialize(self, data):
        # Read the serialized values in preorder.
        values = iter(data.split(","))

        def dfs():
            val = next(values)

            # N represents a missing node.
            if val == "N":
                return None

            # Reconstruct the current node.
            node = TreeNode(int(val))

            # Reconstruct its left and right subtrees.
            node.left = dfs()
            node.right = dfs()

            return node

        return dfs()

# The core concept is converting a binary tree into a string (serialization) and reconstructing the original tree from that string (deserialization). Use preorder traversal and special markers such as null to preserve the tree structure.