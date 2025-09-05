import time
import json
import random
import datetime

# Services and log levels to simulate
services = ["auth-service", "payment-service", "search-service"]
levels = ["INFO", "WARN", "ERROR"]

def generate_log():
    return {
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "service": random.choice(services),
        "level": random.choice(levels),
        "latency_ms": random.randint(50, 500),
        "message": "Simulated log event"
    }

if __name__ == "__main__":
    while True:
        log = generate_log()
        print(json.dumps(log))  # print to stdout
        time.sleep(1)  # wait 1 second
