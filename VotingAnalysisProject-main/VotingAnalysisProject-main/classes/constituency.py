class Constituency:
    def __init__(self, name, country, total_registered_voters, votes_cast, results):
        #Initialize a Constituency with its details.
        self.name = name
        self.country = country
        self.total_registered_voters = total_registered_voters
        self.votes_cast = votes_cast
        self.candidates = []
        self.results = results
    def add_candidate(self, candidate):
        #Add an MP to the list of candidates.
        self.candidates.append(candidate)

    def calculate_turnout(self):
        #Calculate voter turnout as a percentage.
        if self.total_registered_voters > 0:
            return (self.votes_cast / self.total_registered_voters) * 100
        return 0

    def __str__(self):
        #Return a string representation of the Constituency.
        return (f"{self.name} ({self.country}): {self.votes_cast} votes cast, "
                f"{len(self.candidates)} candidates, "
                f"Turnout: {self.calculate_turnout():.2f}%")
