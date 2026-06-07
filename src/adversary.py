class AdversaryNode:
    def __init__(self, node_id):
        self.node_id = node_id

    def send_prepare(self):
        print(f"Node {self.node_id} (Malicious) started attack\n")

        print("To Node 2 -> PREPARE(TX001 : Pay Rs 100)")
        print("To Node 3 -> PREPARE(TX001 : Pay Rs 1000)")
        print("To Node 4 -> PREPARE(TX001 : Pay Rs 500)")

        print("\nConflict Detected!")
        print("PBFT rejected malicious messages")


# Create malicious node
adversary = AdversaryNode(99)

# Launch attack
adversary.send_prepare()