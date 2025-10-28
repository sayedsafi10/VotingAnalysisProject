class Party:
    def __init__(self, name):
        #Initialize a Party with its name.
        self.name = name
        self.total_votes = 0
        self.mps = []

    def add_votes(self, votes):
        #Add votes to the party's total.
        self.total_votes += votes

    def add_mp(self, mp):
        #Add an MP to the party's list of MPs.
        self.mps.append(mp)

    def __str__(self):
        #Return a string representation of the Party.
        return f"{self.name}: {self.total_votes} votes ({len(self.mps)} MPs)"

