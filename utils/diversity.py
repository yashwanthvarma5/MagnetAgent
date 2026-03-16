class DiversityFilter:

    def __init__(self):

        self.seen=set()


    def fingerprint(self,candidate):

        elements=sorted(candidate["composition"].keys())

        return tuple(elements)


    def is_diverse(self,candidate):

        fp=self.fingerprint(candidate)

        if fp in self.seen:
            return False

        self.seen.add(fp)

        return True