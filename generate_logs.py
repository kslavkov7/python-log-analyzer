import random

ips = ["192.168.1.1", "192.168.1.2", "192.168.1.3", "192.168.1.4", "192.168.1.5", "192.168.1.6", "192.168.1.7", "192.168.1.8"]
endpoints = ["/home", "/login", "/api", "/dashboard"]
statuses = ["200", "200", "200", "404", "500"] 

with open("big_sample.log", "w") as f:
    for _ in range(1000):
        ip = random.choice(ips)
        endpoint = random.choice(endpoints)
        status = random.choice(statuses)
        line = f'{ip} - - "GET {endpoint} HTTP/1.1" {status}\n'
        f.write(line)

