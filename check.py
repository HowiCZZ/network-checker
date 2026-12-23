from datetime import datetime
import subprocess

with open("hosts.txt", encoding="utf-8") as f:
    hosts = [
        line.strip()
        for line in f
        if line.strip() and not line.lstrip().startswith("#")
    ]

for host in hosts:
    result = subprocess.run(
        ["ping", "-4", "-n", "1", host],
        capture_output=True,
        text=True,
    )
    status = "UP" if "TTL=" in result.stdout else "NO REPLY"
    print(f"{host}: {status}")
    with open("results.txt", "a", encoding="utf-8") as log:
        log.write(f"{datetime.now():%Y-%m-%d %H:%M} {host}: {status}\n")
