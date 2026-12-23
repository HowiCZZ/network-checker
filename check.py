import subprocess

hosts = ["8.8.8.8", "1.1.1.1", "github.com"]

for host in hosts:
    result = subprocess.run(["ping", "-4", "-n", "1", host],
                            capture_output=True, text=True)
    status = "UP" if "TTL=" in result.stdout else "NO REPLY"
    print(f"{host}: {status}")
