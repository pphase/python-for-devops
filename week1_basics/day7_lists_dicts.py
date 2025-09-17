servers = {"web1": "192.168.1.10", "db1": "192.168.1.20"}
for name, ip in servers.items():
    print(f"{name} -> {ip}")
