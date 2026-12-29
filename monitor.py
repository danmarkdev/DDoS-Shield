import csv
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone

URL = os.environ.get("SHIELD_URL", "https://drosalejos.vercel.app/api/shield")
LOG_FILE = "attackers.csv"
FIELDS = ["time", "ip", "path", "dropped", "block_seconds"]
MANILA = timezone(timedelta(hours=8))
INTERVAL = 5
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def stamp(milliseconds=None):
    moment = datetime.now(MANILA) if milliseconds is None else datetime.fromtimestamp(milliseconds / 1000, MANILA)
    return moment.strftime("%Y-%m-%d %H:%M:%S")


def load_history():
    if not os.path.exists(LOG_FILE):
        return {}
    with open(LOG_FILE, newline="") as file:
        return {(row["time"], row["ip"]): row for row in csv.DictReader(file)}


def save_history(history):
    with open(LOG_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(history.values())


def fetch_status():
    request = urllib.request.Request(URL, headers={"User-Agent": "DDoS-Shield-Monitor"})
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.load(response)


def record(history, attacks):
    changed = False
    for attack in attacks:
        row = {
            "time": stamp(attack["time"]),
            "ip": attack["ip"],
            "path": attack["path"],
            "dropped": str(attack["dropped"]),
            "block_seconds": str(int(attack["duration"])),
        }
        key = (row["time"], row["ip"])
        if key not in history:
            print(f"{RED}[ALERT] {row['time']} blocked {row['ip']} on {row['path']} for {row['block_seconds']}s{RESET}")
        if history.get(key) != row:
            history[key] = row
            changed = True
    if changed:
        save_history(history)


def check(history):
    try:
        data = fetch_status()
        record(history, data["attacks"])
        color = RED if data["active"] else GREEN
        state = "UNDER ATTACK" if data["active"] else "SECURE"
        print(f"{color}[{stamp()}] {state} | requests {data['inspected']} | blocked {data['blocked']} | attackers {data['active']}{RESET}")
    except (OSError, ValueError, KeyError) as error:
        print(f"{YELLOW}[{stamp()}] NOT CONNECTED: {error}{RESET}")


def main():
    history = load_history()
    print(">_ DDOS_SHIELD MONITOR")
    print(f"Watching {URL}")
    if "--once" in sys.argv:
        check(history)
        return
    print(f"Saved attackers: {len(history)} | Press Ctrl+C to stop")
    while True:
        check(history)
        time.sleep(INTERVAL)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nMonitor stopped.")

