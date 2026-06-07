
import time

# ======================================================
# PART 1: LEADER ELECTION
# ======================================================
def run_leader_election():
    NUM_NODES = 5
    leader = 5

    print("\n" + "=" * 60)
    print("LEADER ELECTION")
    print("=" * 60)

    print("Initial Leader Election")

    for node in range(1, NUM_NODES + 1):
        if node == leader:
            print(f"Node {node} is Leader")
        else:
            print(f"Node {node} is Follower")

    for _ in range(3):
        print(f"Leader {leader} heartbeat")
        time.sleep(1)

    print("\n*** Leader Crashed ***\n")
    time.sleep(1)

    print("Node 5: Leader failure detected\n")

    leader = 4
    print(f"New Leader Elected: Node {leader}\n")

    for _ in range(3):
        print(f"Leader {leader} heartbeat")
        time.sleep(1)


# ======================================================
# PART 2: PAXOS CONSENSUS
# ======================================================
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


def run_paxos():
    print("\n" + "=" * 60)
    print("PAXOS CONSENSUS")
    print("=" * 60)

    acceptors = [Acceptor(i) for i in range(1, 6)]

    proposer = Proposer(
        proposal_id=1,
        value="Transaction_100",
        acceptors=acceptors
    )

    result = proposer.propose()
    print("\nFinal Result:", result)


# ======================================================
# PART 3: PBFT CONSENSUS
# ======================================================
class PBFTNode:
    def __init__(self, node_id):
        self.node_id = node_id

    def pre_prepare(self, request):
        print(f"Node {self.node_id}: PRE-PREPARE received -> {request}")

    def prepare(self, request):
        print(f"Node {self.node_id}: PREPARE sent for -> {request}")

    def commit(self, request):
        print(f"Node {self.node_id}: COMMIT sent for -> {request}")

    def reply(self, request):
        print(f"Node {self.node_id}: REPLY sent for -> {request}")


def run_pbft():
    print("\n" + "=" * 60)
    print("PBFT CONSENSUS")
    print("=" * 60)

    nodes = [PBFTNode(i) for i in range(1, 6)]

    request = "Transfer ₹100"

    print("\n===== CLIENT REQUEST =====")
    print(f"Client -> Primary: {request}")

    print("\n===== PRE-PREPARE PHASE =====")
    for node in nodes:
        node.pre_prepare(request)

    print("\n===== PREPARE PHASE =====")
    for node in nodes:
        node.prepare(request)

    prepare_count = len(nodes)

    if prepare_count >= 4:
        print("\nPrepare quorum achieved!")

        print("\n===== COMMIT PHASE =====")
        for node in nodes:
            node.commit(request)

        commit_count = len(nodes)

        if commit_count >= 4:
            print("\nCommit quorum achieved!")

            print("\n===== REPLY PHASE =====")
            for node in nodes:
                node.reply(request)

            print("\nConsensus Achieved Successfully!")
        else:
            print("\nCommit quorum NOT achieved. Consensus Failed.")
    else:
        print("\nPrepare quorum NOT achieved. Consensus Failed.")


# ======================================================
# MAIN EXECUTION
# ======================================================
if __name__ == "__main__":
    run_leader_election()
    run_paxos()
    run_pbft()
