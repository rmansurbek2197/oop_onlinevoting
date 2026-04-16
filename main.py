class Poll:
    def __init__(self, question):
        self.question = question
        self.options = {}
        self.voters = set()

    def add_option(self, option):
        self.options[option] = 0

    def vote(self, voter_id, option):
        if voter_id in self.voters:
            return False
        if option in self.options:
            self.options[option] += 1
            self.voters.add(voter_id)
            return True

    def result(self):
        return self.options
