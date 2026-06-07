class Acceptor:
    def __init__(self, id):
        self.id = id
        self.promised_id = -1
        self.accepted_id = -1
        self.accepted_value = None

    def prepare(self, proposal_id):
        if proposal_id > self.promised_id:
            self.promised_id = proposal_id
            return True, self.accepted_id, self.accepted_value
        return False, None, None

    def accept(self, proposal_id, value):
        if proposal_id >= self.promised_id:
            self.promised_id = proposal_id
            self.accepted_id = proposal_id
            self.accepted_value = value
            return True
        return False


class Proposer:
    def __init__(self, proposal_id, value, acceptors):
        self.proposal_id = proposal_id
        self.value = value
        self.acceptors = acceptors

    def propose(self):
        print(f"\nProposer starts proposal {self.proposal_id}")

        promises = []
        for acceptor in self.acceptors:
            ok, acc_id, acc_val = acceptor.prepare(self.proposal_id)
            if ok:
                promises.append((acc_id, acc_val))
                print(f"Acceptor {acceptor.id} PROMISE")

        majority = len(self.acceptors) // 2 + 1

        if len(promises) < majority:
            print("Not enough promises.")
            return None

        accepted_count = 0
        for acceptor in self.acceptors:
            if acceptor.accept(self.proposal_id, self.value):
                accepted_count += 1
                print(f"Acceptor {acceptor.id} ACCEPTED {self.value}")

        if accepted_count >= majority:
            print(f"\nConsensus reached on value: {self.value}")
            return self.value

        print("Consensus failed.")
        return None


acceptors = [
    Acceptor(1),
    Acceptor(2),
    Acceptor(3),
    Acceptor(4),
    Acceptor(5)
]

proposer = Proposer(
    proposal_id=1,
    value="Transaction_100",
    acceptors=acceptors
)

result = proposer.propose()

print("\nFinal Result:", result)