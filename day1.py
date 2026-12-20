log_line = "Dec 20 10:15:01 ubuntu sshd[1234]: Failed password for root from 192.168.56.101 port 52144 ssh2"
print(log_line)
print("Length of line:", len(log_line))

if "Failed password" in log_line:
    print("This is a failed login attempt")