failed = {}

with open("sample_logs/auth.log") as f:
    for line in f:
        if "Failed password" in line:
            words = line.split()
            position = words.index("from")
            ip = words[position + 1]
            if ip in failed:
                failed[ip] = failed[ip] + 1
            else:
                failed[ip] = 1

print(failed)