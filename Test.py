import paramiko as pm
import json

# Load credentials from setting.json
with open("setting.json") as f:
    setting = json.load(f)

# Get first node config (replace with actual node name as needed)
node_config = list(setting.values())[0]
ip = node_config["ip"]
username = node_config["username"]
password = node_config["password"]
port = 8022 if node_config.get("connect_mode") == "termux" else 22

ssh = pm.SSHClient()
ssh.set_missing_host_key_policy(pm.AutoAddPolicy())
ssh.connect(hostname=ip, username=username, password=password, port=port)
print(f"connection to {ip}")
chan = ssh.invoke_shell()
while True:
    if chan.recv_ready:
        output = chan.recv(2048).decode('utf-8')
        print(output, end="")
        cmd = input(">>> ")
        if cmd == "close":
            break
        chan.send(cmd+"\n")
ssh.close()