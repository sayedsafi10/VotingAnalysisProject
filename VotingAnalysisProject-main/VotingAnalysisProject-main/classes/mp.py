class Mp:
    def __init__(self, name, party, constituency, votes_received, gender):
        #Initialize an MP with their name, party, constituency, and votes received.
        self.name = name
        self.party = party
        self.constituency = constituency
        self.votes_received = votes_received
        self.gender = gender

    def __str__(self):
        #Return a string representation of the MP.
        return f"{self.name} ({self.party}) - {self.constituency}: {self.votes_received} votes"