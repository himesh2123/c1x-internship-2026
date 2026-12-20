import json
import os

FILE_NAME = "rtb_logs.json"

DEFAULT_LOGS = [
    {"request_id": "req_101", "bidder": "AlphaDSP", "bid_cpm": 3.40, "latency_ms": 42, "status": 200},
    {"request_id": "req_102", "bidder": "BetaAds", "bid_cpm": 2.85, "latency_ms": 118, "status": 200},
    {"request_id": "req_103", "bidder": "GammaRTB", "bid_cpm": 0.00, "latency_ms": 35, "status": 204},
    {"request_id": "req_104", "bidder": "AlphaDSP", "bid_cpm": 4.10, "latency_ms": 55, "status": 200},
    {"request_id": "req_105", "bidder": "DeltaBid", "bid_cpm": 0.00, "latency_ms": 210, "status": 500},
]

def load_logs():
    if not os.path.exists(FILE_NAME):
        save_logs(DEFAULT_LOGS)
        return DEFAULT_LOGS
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_logs(logs):
    with open(FILE_NAME, "w") as f:
        json.dump(logs, f, indent=2)

def show_report(logs):
    if not logs:
        print("No logs found.")
        return

    total = len(logs)
    valid_bids = [x for x in logs if x["status"] == 200 and x["bid_cpm"] > 0]
    errors = [x for x in logs if x["status"] >= 500]
    no_bids = [x for x in logs if x["status"] == 204]
    slow = [x for x in logs if x["latency_ms"] > 100]

    avg_latency = sum(x["latency_ms"] for x in logs) / total
    avg_cpm = sum(x["bid_cpm"] for x in valid_bids) / len(valid_bids) if valid_bids else 0
    highest_bid = max(valid_bids, key=lambda x: x["bid_cpm"]) if valid_bids else None

    print("\n--- RTB Auction Log Summary ---")
    print(f"Total requests : {total}")
    print(f"Valid bids (200): {len(valid_bids)} | No-bid (204): {len(no_bids)} | Server errors (5xx): {len(errors)}")
    print(f"Avg latency    : {avg_latency:.1f} ms | Slow (>100ms): {len(slow)}")
    print(f"Avg bid CPM    : ${avg_cpm:.2f}")
    if highest_bid:
        print(f"Top bid        : ${highest_bid['bid_cpm']:.2f} by {highest_bid['bidder']} ({highest_bid['request_id']})")
    print("-------------------------------")

def add_log(logs):
    req_id = f"req_{101 + len(logs)}"
    bidder = input("Bidder name (e.g., AlphaDSP): ").strip() or "UnknownDSP"
    try:
        bid_cpm = float(input("Bid CPM in $ (0 for no-bid): ").strip())
        latency_ms = int(input("Latency in ms: ").strip())
        status = int(input("HTTP Status (200, 204, or 500): ").strip())
    except ValueError:
        print("Invalid number entered. Entry cancelled.")
        return

    new_entry = {
        "request_id": req_id,
        "bidder": bidder,
        "bid_cpm": bid_cpm,
        "latency_ms": latency_ms,
        "status": status
    }
    logs.append(new_entry)
    save_logs(logs)
    print(f"Saved {req_id} to {FILE_NAME}.")

def main():
    logs = load_logs()
    while True:
        print("\n1. View RTB Summary Report")
        print("2. View All Raw Logs")
        print("3. Add New Bid Log")
        print("4. Exit")

        choice = input("Pick an option (1-4): ").strip()
        if choice == "1":
            show_report(logs)
        elif choice == "2":
            for entry in logs:
                print(entry)
        elif choice == "3":
            add_log(logs)
        elif choice == "4":
            print("Done!")
            break
        else:
            print("Invalid choice. Pick 1-4.")

if __name__ == "__main__":
    main()
