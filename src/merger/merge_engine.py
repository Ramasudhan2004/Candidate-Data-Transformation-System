from src.merger.duplicate_detector import DuplicateDetector
from src.merger.merge_strategy import MergeStrategy


class MergeEngine:

    def __init__(self):
        self.detector = DuplicateDetector()
        self.strategy = MergeStrategy()

    def merge_candidates(self, candidates):
        merged = []

        # Index maps for O(1) duplicate lookup instead of O(n) scan
        email_index: dict[str, int] = {}
        phone_index: dict[str, int] = {}
        name_index: dict[str, int] = {}

        for candidate in candidates:
            match_idx = self._find_duplicate_index(candidate, email_index, phone_index, name_index)

            if match_idx is not None:
                merged[match_idx] = self.strategy.merge(merged[match_idx], candidate)
                self._update_index(merged[match_idx], match_idx, email_index, phone_index, name_index)
            else:
                idx = len(merged)
                merged.append(candidate)
                self._update_index(candidate, idx, email_index, phone_index, name_index)

        return merged

    def _find_duplicate_index(self, candidate, email_index, phone_index, name_index):
        for email in candidate.emails:
            key = email.lower().strip()
            if key in email_index:
                return email_index[key]

        for phone in candidate.phones:
            key = phone.strip()
            if key in phone_index:
                return phone_index[key]

        name_key = candidate.full_name.strip().lower()
        if name_key and name_key in name_index:
            return name_index[name_key]

        return None

    def _update_index(self, candidate, idx, email_index, phone_index, name_index):
        for email in candidate.emails:
            email_index[email.lower().strip()] = idx

        for phone in candidate.phones:
            phone_index[phone.strip()] = idx

        name_key = candidate.full_name.strip().lower()
        if name_key:
            name_index[name_key] = idx
