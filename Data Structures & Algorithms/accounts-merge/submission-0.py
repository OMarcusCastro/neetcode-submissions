class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        email_to_ids = {}
        for i, account in enumerate(accounts):
            for email in account[1:]:
                email_to_ids.setdefault(email, []).append(i)

        visited = set()
        merged = []

        def dfs(idx, emails):
            if idx in visited:
                return
            visited.add(idx)
            for email in accounts[idx][1:]:
                emails.add(email)
                for neighbor in email_to_ids[email]:
                    dfs(neighbor, emails)

        for i, account in enumerate(accounts):
            if i in visited:
                continue
            emails = set()
            dfs(i, emails)
            merged.append([account[0]] + sorted(emails))
        return merged