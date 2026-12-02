# LeetCode 1268 – Search Suggestions System

# Optimal Approach: Sorting + Binary Search
# Complexity: Time: O(N log N + M × N × L), Space: O(N × L)

class Solution(object):
    def suggestedProducts(self, products, searchWord):

        # Sort products lexicographically
        products.sort()

        # Initialize the result list
        result = []

        # Initialize the search prefix
        prefix = ""

        # Traverse each character of the search word
        for char in searchWord:

            # Add the current character to the prefix
            prefix += char

            # Initialize the suggestions list
            suggestions = []

            # Find products starting with the current prefix
            for product in products:

                # Check whether the product matches the prefix
                if product.startswith(prefix):

                    # Add the matching product to suggestions
                    suggestions.append(product)

                # Stop after collecting three suggestions
                if len(suggestions) == 3:
                    break

            # Store suggestions for the current prefix
            result.append(suggestions)

        # Return suggestions for all search prefixes
        return result


# The core concept is to use sorting and prefix matching to find the three lexicographically smallest products for every prefix of the search word. First, sort all products alphabetically so that matching products appear in lexicographical order. Then traverse each character of the search word and build the prefix one character at a time. For every prefix, check all products and collect those that start with the current prefix. Stop after finding three matching products because only the first three lexicographically smallest suggestions are required. If no product matches the prefix, store an empty list. Finally, return the list containing suggestions for every prefix.