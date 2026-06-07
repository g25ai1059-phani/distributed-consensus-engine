class Node:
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


# --------------------------
# Create PBFT Nodes
# --------------------------
nodes = [
    Node(1),
    Node(2),
    Node(3),
    Node(4),
    Node(5)
]

primary = nodes[0]

request = "Transfer ₹100"

# --------------------------
# Client Request
# --------------------------
print("\n===== CLIENT REQUEST =====")
print(f"Client -> Primary: {request}")

# --------------------------
# PRE-PREPARE PHASE
# --------------------------
print("\n===== PRE-PREPARE PHASE =====")
for node in nodes:
    node.pre_prepare(request)

# --------------------------
# PREPARE PHASE
# --------------------------
print("\n===== PREPARE PHASE =====")
for node in nodes:
    node.prepare(request)

prepare_count = len(nodes)

# For 5 nodes, PBFT requires 2f + 1 = 4 votes
if prepare_count >= 4:
    print("\nPrepare quorum achieved!")

    # --------------------------
    # COMMIT PHASE
    # --------------------------
    print("\n===== COMMIT PHASE =====")
    for node in nodes:
        node.commit(request)

    commit_count = len(nodes)

    if commit_count >= 4:
        print("\nCommit quorum achieved!")

        # --------------------------
        # REPLY PHASE
        # --------------------------
        print("\n===== REPLY PHASE =====")
        for node in nodes:
            node.reply(request)

        print("\nConsensus Achieved Successfully!")
    else:
        print("\nCommit quorum NOT achieved. Consensus Failed.")
else:
    print("\nPrepare quorum NOT achieved. Consensus Failed.")