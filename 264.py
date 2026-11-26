# 648. Replace Words

# Optimal Approach: Hash Set + Prefix Search
# Complexity: Time: O(N x L^2), Space: O(D)
# N = Number of words in sentence
# L = Maximum word length
# D = Total characters in dictionary roots

class Solution:
    def replaceWords(self, dictionary, sentence):

        # Store dictionary roots in a set
        roots = set(dictionary)

        # Split sentence into individual words
        words = sentence.split()

        # Stores the replaced words
        result = []

        # Process each word
        for word in words:

            # Stores the shortest matching root
            replacement = word

            # Check every possible prefix
            for i in range(1, len(word) + 1):

                # Extract current prefix
                prefix = word[:i]

                # Check whether prefix exists in dictionary
                if prefix in roots:

                    # Choose the shortest matching root
                    replacement = prefix
                    break

            # Add replaced word to result
            result.append(replacement)

        # Join words back into a sentence
        return " ".join(result)


# Core Concept: The core concept is Prefix Search using a Hash Set. We store all dictionary roots in a set for fast lookup. Then we process each word in the sentence and generate its prefixes from shortest to longest. If a prefix exists in the dictionary, we replace the word with that prefix and stop searching. Otherwise, we keep the original word. Finally, we join all processed words into a sentence.