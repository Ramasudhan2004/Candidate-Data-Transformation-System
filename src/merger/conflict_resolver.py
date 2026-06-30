class ConflictResolver:

    def resolve(self, value1, value2):
        # Return whichever value is non-empty; if both exist, prefer the longer/richer one
        if not value2:
            return value1
        if not value1:
            return value2
        return value2 if len(str(value2)) > len(str(value1)) else value1
