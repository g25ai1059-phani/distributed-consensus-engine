import time

class Client:
    def __init__(self, client_id):
        self.client_id = client_id

    def send_request(self, request):
        print(f"\n[CLIENT {self.client_id}] Sending request: {request}")
        return request

    def receive_reply(self, node_id, result):
        print(
            f"[CLIENT {self.client_id}] "
            f"Received reply from Node {node_id}: {result}"
        )


if __name__ == "__main__":
    client = Client(1)

    request = client.send_request("Transfer ₹100")

    # Simulated PBFT processing
    time.sleep(1)

    client.receive_reply(1, "Transaction Committed")
    client.receive_reply(2, "Transaction Committed")
    client.receive_reply(3, "Transaction Committed")
    client.receive_reply(4, "Transaction Committed")

    print("\nConsensus confirmed by majority of replicas.")