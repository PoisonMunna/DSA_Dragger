# 721 – Accounts Merge

# Optimal Approach: Union Find (Disjoint Set Union – DSU) + HashMap
# Complexity: Time: O(N × K × α(N) + NK log(NK)), Space: O(N × K)

class Solution(object):
    def accountsMerge(self, accounts):

        # Get the total number of accounts
        n = len(accounts)

        # Initialize the DSU parent array
        parent = [i for i in range(n)]

        # Find function with path compression
        def find(x):

            # Find the root parent of the account
            if parent[x] != x:
                parent[x] = find(parent[x])

            # Return the root parent
            return parent[x]

        # Union function to connect two accounts
        def union(u, v):

            # Find the root parents of both accounts
            rootU = find(u)
            rootV = find(v)

            # Check if both accounts belong to the same component
            if rootU == rootV:
                return

            # Merge both components
            parent[rootV] = rootU

        # Store the first account associated with each email
        email_to_account = {}

        # Traverse all accounts
        for i, account in enumerate(accounts):

            # Traverse all emails in the current account
            for email in account[1:]:

                # Check whether the email already exists
                if email in email_to_account:

                    # Merge the current account with the previous account
                    union(i, email_to_account[email])

                # Otherwise, store the account index for this email
                else:
                    email_to_account[email] = i

        # Store all emails grouped by their root account
        merged_emails = {}

        # Traverse all emails and their associated accounts
        for email, account_index in email_to_account.items():

            # Find the root account of the current email
            root = find(account_index)

            # Create an email list for the root account if needed
            if root not in merged_emails:
                merged_emails[root] = []

            # Add the email to the corresponding account
            merged_emails[root].append(email)

        # Store the final merged accounts
        result = []

        # Traverse all merged account groups
        for root, emails in merged_emails.items():

            # Sort all emails alphabetically
            emails.sort()

            # Get the account holder's name
            name = accounts[root][0]

            # Add the name and sorted emails to the result
            result.append([name] + emails)

        # Return all merged accounts
        return result

# The core concept is to merge accounts that share at least one common email address. First, initialize DSU to represent each account as a separate component. Then use a HashMap to store the account associated with each email. If an email appears again, merge both accounts using the Union operation. After processing all accounts, group emails according to their root parent. Finally, sort the emails alphabetically, attach the account holder's name, and return the merged accounts. This approach efficiently combines DSU and HashMap to solve the problem.