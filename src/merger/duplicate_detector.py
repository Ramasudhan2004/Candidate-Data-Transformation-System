class DuplicateDetector:

    def is_duplicate(self, candidate1, candidate2) -> bool:
        # Use sets built once for O(1) intersection lookup
        emails1 = {e.lower().strip() for e in candidate1.emails if e}
        emails2 = {e.lower().strip() for e in candidate2.emails if e}
        if emails1 & emails2:
            return True

        phones1 = {p.strip() for p in candidate1.phones if p}
        phones2 = {p.strip() for p in candidate2.phones if p}
        if phones1 & phones2:
            return True

        name1 = candidate1.full_name.strip().lower()
        name2 = candidate2.full_name.strip().lower()
        if name1 and name2 and name1 == name2:
            return True

        return False
