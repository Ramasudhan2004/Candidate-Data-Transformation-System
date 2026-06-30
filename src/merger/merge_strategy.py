from copy import deepcopy

from src.merger.conflict_resolver import ConflictResolver


class MergeStrategy:

    def __init__(self):
        self._resolver = ConflictResolver()

    def merge(self, candidate1, candidate2):
        merged = deepcopy(candidate1)

        # Emails — deduplicate preserving order, normalized
        seen_emails = {e.lower().strip() for e in merged.emails}
        for email in candidate2.emails:
            key = email.lower().strip()
            if key not in seen_emails:
                seen_emails.add(key)
                merged.emails.append(email)

        # Phones — deduplicate preserving order
        seen_phones = {p.strip() for p in merged.phones}
        for phone in candidate2.phones:
            key = phone.strip()
            if key not in seen_phones:
                seen_phones.add(key)
                merged.phones.append(phone)

        # Skills — deduplicate by lowercase name using dict for O(1) lookup
        skill_map = {s.name.lower(): s for s in merged.skills}
        for skill in candidate2.skills:
            key = skill.name.lower()
            if key not in skill_map:
                skill_map[key] = skill
                merged.skills.append(skill)

        # Experience — deduplicate by (company, title) pair
        exp_keys = {(e.company.lower(), e.title.lower()) for e in merged.experience}
        for exp in candidate2.experience:
            key = (exp.company.lower(), exp.title.lower())
            if key not in exp_keys:
                exp_keys.add(key)
                merged.experience.append(exp)

        # Education — deduplicate by (institution, degree) pair
        edu_keys = {(e.institution.lower(), e.degree.lower()) for e in merged.education}
        for edu in candidate2.education:
            key = (edu.institution.lower(), edu.degree.lower())
            if key not in edu_keys:
                edu_keys.add(key)
                merged.education.append(edu)

        # Scalar fields — use conflict resolver to pick the best value
        merged.headline = self._resolver.resolve(merged.headline, candidate2.headline)
        merged.links.linkedin = self._resolver.resolve(merged.links.linkedin, candidate2.links.linkedin)
        merged.links.github = self._resolver.resolve(merged.links.github, candidate2.links.github)
        merged.links.portfolio = self._resolver.resolve(merged.links.portfolio, candidate2.links.portfolio)

        return merged
