from Mono_py11 import Normalizer, Lexer, load_rule
import os
import sys
import json
import time
import socket
import traceback
import paramiko as pm

show_pass = False  # Not config !!!

# ══════════════════════════════════════════════════════════════
#  Network / SSH Helpers
# ══════════════════════════════════════════════════════════════

def is_host_online(ip: str, port: int = 22, timeout: float = 3.0) -> bool:
    try:
        with socket.create_connection((ip, port), timeout=timeout):
            return True
    except (socket.timeout, ConnectionRefusedError, OSError):
        return False


def check_all_nodes(setting: dict) -> dict:
    status = {}
    print("\nChecking node status...")
    for name, node in setting.items():
        if name == "setting":
            continue
        port   = 8022 if node.get("connect_mode") == "termux" else 22
        online = is_host_online(node["ip"], port=port)
        status[name] = online
        icon = "[+]" if online else "[-]"
        print(f"  {icon} {name:20s}  {node['ip']}:{port}  {'online' if online else 'offline'}")
    return status


def recv_output(ch, timeout: float = 10.0, idle_timeout: float = 0.5) -> str:
    output   = ""
    ch.settimeout(idle_timeout)
    deadline = time.time() + timeout
    try:
        while time.time() < deadline:
            try:
                chunk = ch.recv(4096).decode("utf-8", errors="replace")
                if not chunk:
                    break
                output += chunk
                stripped = output.rstrip()
                if any(stripped.endswith(p) for p in ["$", "#", ">", "%"]):
                    break
            except Exception:
                break
    finally:
        ch.settimeout(None)
    return output


def disconnect_all(ssh_map: dict, msg: str = "Disconnecting all devices..."):
    print(msg)
    for name, node in ssh_map.items():
        try:
            node["ssh"].close()
            node["sftp"].close()
            print(f"  [OK] Disconnected: {name}")
        except Exception as e:
            print(f"  [XX] Failed to disconnect {name}: {e}")


# ══════════════════════════════════════════════════════════════
#  Return Signal
# ══════════════════════════════════════════════════════════════

class ReturnSignal(Exception):
    def __init__(self, value: str):
        self.value = value


# ══════════════════════════════════════════════════════════════
#  Execution Engine
# ══════════════════════════════════════════════════════════════

class Execution:
    def __init__(self, ir: list, ssh_map: dict):
        self.pos      = 0
        self.ir       = ir
        self.ssh_map  = ssh_map

        self.variable: dict = {}
        self.const:    dict = {}
        self.func:     dict = {}
        self.label:    dict = {}

        self.commands = {
            "set_var"       : self.set_var,
            "set_const"     : self.set_const,
            "update_var"    : self.update_var,
            "delete_var"    : self.delete_var,
            "print_vars"    : self.print_vars,
            "server_execto" : self.server_execto,
            "check_node"    : self.cmd_check_node,
            "check_all"     : self.cmd_check_all,
            "master_print"  : self.master_print,
            "wait"          : self.wait,
            "filetp_get"    : self.filetp_get,
            "filetp_put"    : self.filetp_put,
            "getcmd"        : self.getcmd,
            "cmd_exec"      : self.cmd_exec,
            "for_loop"      : self.for_loop,
            "while_loop"    : self.while_loop,
            "calc_eval"     : self.calc_eval,
            "calc_eval_ret" : self.calc_eval_ret,
            "input"         : self.input_cmd,
            "import"        : self.import_cmd,
            "run_python"    : self.run_python,
        }

    # ══════════════════════════════════════════════════════════
    #  Misc commands
    # ══════════════════════════════════════════════════════════
    def run_python(self, data):
        code = data[0]["value"]
        exec(code, self.variable)

    def import_cmd(self, data):
        path_file = data[0]["value"]
        try:
            with open(path_file, "r", encoding="utf-8") as f:
                data = f.read()
                tokens = Lexer(data).run()
                ir = Normalizer(tokens).parse()
                self._exec_block(ir)
        except:
            raise Exception("Import Error.")

    def input_cmd(self, data):
        p = data[1]["value"]
        name = data[0]["value"]
        cmd = input(p)
        self.variable[name] = cmd

    def getcmd(self, data: list):
        for i in data:
            cmd  = i["value"]
            text = self.analyze_variables(cmd)
            os.system(text)

    def cmd_exec(self, data: list):
        if not data:
            return
        cmd_string = data[0]["value"] if isinstance(data[0], dict) else str(data[0])
        text = self.analyze_variables(cmd_string)
        print(f"[CMD] {text}")
        os.system(text)

    def filetp_put(self, data: list):
        name  = data[0]["value"]
        path1 = data[1]["value"]
        path2 = data[2]["value"]
        print(f"[FILE] upload {path1} → {path2}")
        if name not in self.ssh_map:
            raise Exception(f"Node '{name}' not in list — cannot upload {path1}")
        self.ssh_map[name]["sftp"].put(path1, path2)

    def filetp_get(self, data: list):
        name  = data[0]["value"]
        path1 = data[2]["value"]
        path2 = data[1]["value"]
        print(f"[FILE] download {path1} → {path2}")
        if name not in self.ssh_map:
            raise Exception(f"Node '{name}' not in list — cannot download {path1}")
        self.ssh_map[name]["sftp"].get(path1, path2)

    def wait(self, data: list):
        t = data[0]["value"]
        time.sleep(int(t))

    # ══════════════════════════════════════════════════════════
    #  Variable / Const commands
    # ══════════════════════════════════════════════════════════

    def set_var(self, data: list):
        name  = data[0]["value"]
        value = self.resolve(data[1]["value"])
        if name in self.const:
            raise Exception(f"Cannot assign to const '{name}'")
        self.variable[name] = value
        if debug:
            print(f"[VAR]    {name} = {value!r}")

    def set_const(self, data: list):
        name  = data[0]["value"]
        value = self.resolve(data[1]["value"])
        if name in self.const:
            raise Exception(f"Const '{name}' is already defined")
        if name in self.variable:
            raise Exception(f"Name '{name}' is already used as a variable")
        self.const[name] = value
        if debug:
            print(f"[CONST]  {name} = {value!r}")

    def update_var(self, data: list):
        name  = data[0]["value"]
        value = self.resolve(data[1]["value"])
        if name not in self.variable:
            raise Exception(f"Variable '{name}' not found — use set_var to create it first")
        self.variable[name] = value
        if debug:
            print(f"[UPDATE] {name} = {value!r}")

    def delete_var(self, data: list):
        name = data[0]["value"]
        if name in self.const:
            raise Exception(f"Cannot delete const '{name}'")
        if name not in self.variable:
            raise Exception(f"Variable '{name}' not found")
        del self.variable[name]
        if debug:
            print(f"[DELETE] {name}")

    def print_vars(self, _data):
        print("── Variables ──────────────────────────")
        if self.variable:
            for k, v in self.variable.items():
                print(f"  {k:20s} = {v!r}")
        else:
            print("  (empty)")
        print("── Constants ──────────────────────────")
        if self.const:
            for k, v in self.const.items():
                print(f"  {k:20s} = {v!r}")
        else:
            print("  (empty)")
        print("── Functions ──────────────────────────")
        if self.func:
            for k, v in self.func.items():
                print(f"  {k:20s}  params={v['params']}")
        else:
            print("  (empty)")
        print("───────────────────────────────────────")

    # ══════════════════════════════════════════════════════════
    #  Online-check commands
    # ══════════════════════════════════════════════════════════

    def cmd_check_node(self, data: list):
        node_name = data[0]["value"]
        if node_name not in self.ssh_map:
            raise Exception(f"Node '{node_name}' not found in SSH map")
        node   = self.ssh_map[node_name]
        port   = 8022 if node.get("connect_mode") == "termux" else 22
        online = is_host_online(node.get("ip", ""), port=port)
        result   = "true" if online else "false"
        var_name = f"{node_name}_online"
        self.variable[var_name] = result
        icon = "[+]" if online else "[-]"
        print(f"  {icon} check_node [{node_name}] → {result}  (saved → var '{var_name}')")

    def cmd_check_all(self, _data):
        print("── check_all nodes ────────────────────")
        for name, node in self.ssh_map.items():
            port   = 8022 if node.get("connect_mode") == "termux" else 22
            online = is_host_online(node.get("ip", ""), port=port)
            result   = "true" if online else "false"
            var_name = f"{name}_online"
            self.variable[var_name] = result
            icon = "[+]" if online else "[-]"
            print(f"  {icon} {name:20s} → {result}  (var '{var_name}')")
        print("───────────────────────────────────────")

    # ══════════════════════════════════════════════════════════
    #  SSH command
    # ══════════════════════════════════════════════════════════

    def server_execto(self, data: list):
        node_name = data[0]["value"]
        if node_name not in self.ssh_map:
            raise Exception(f"Node '{node_name}' not found in SSH map")

        node = self.ssh_map[node_name]
        port = 8022 if node.get("connect_mode") == "termux" else 22
        if not is_host_online(node.get("ip", ""), port=port):
            raise Exception(f"Node '{node_name}' appears to be offline — aborting")

        ch = node["ch"]
        for cmd in data[1:]:
            text = self.analyze_variables(cmd["value"])
            if debug:
                print(f"[SSH→{node_name}] {text}")
            ch.send(text + "\n")
            time.sleep(0.2)
            output = recv_output(ch, timeout=10.0, idle_timeout=0.5)
            if output.strip():
                for line in output.strip().splitlines():
                    print(f"  [{node_name}] {line}")

    # ══════════════════════════════════════════════════════════
    #  Print command
    # ══════════════════════════════════════════════════════════

    def master_print(self, data: list):
        parts = []
        for token in data:
            word = token["value"]
            if word in (",", "+"):
                continue
            parts.append(str(self.resolve(word)))
        print("".join(parts))

    # ══════════════════════════════════════════════════════════
    #  Calc commands
    # ══════════════════════════════════════════════════════════

    @staticmethod
    def _extract_args(tokens: list) -> list:
        skip_types = {"COMMA", "LPAREN", "RPAREN"}
        skip_vals  = {",", "(", ")"}
        return [
            t["value"]
            for t in tokens
            if t.get("type") not in skip_types and t["value"] not in skip_vals
        ]

    def _safe_eval(self, expr):
        res = eval(expr, self.variable)
        return res

    def calc_eval(self, data: list):
        expr   = " ".join(t["value"] for t in data)
        result = self._safe_eval(expr)
        print(f"[calc]   {expr} = {result}")

    def calc_eval_ret(self, data: list):
        var_out = data[-1]["value"]
        expr    = " ".join(t["value"] for t in data[:-1])
        if expr in self.variable:
            expr = self.variable[expr]
        result  = self._safe_eval(expr)
        self.variable[var_out] = result
        if debug:
            print(f"[CALC→]  {var_out} = {result!r}")

    # ══════════════════════════════════════════════════════════
    #  Loop helpers
    # ══════════════════════════════════════════════════════════

    def _parse_range(self, range_expr: str) -> list:
        range_expr = range_expr.strip()
        if not range_expr.startswith("range(") or not range_expr.endswith(")"):
            return None

        args_str = range_expr[6:-1].strip()
        args     = [arg.strip() for arg in args_str.split(",")]

        resolved_args = []
        for arg in args:
            try:
                resolved = self.resolve(arg)
                resolved_args.append(int(resolved))
            except ValueError:
                raise Exception(f"range() argument must be integer, got: {arg!r}")

        if len(resolved_args) == 1:
            return list(range(resolved_args[0]))
        elif len(resolved_args) == 2:
            return list(range(resolved_args[0], resolved_args[1]))
        elif len(resolved_args) == 3:
            return list(range(resolved_args[0], resolved_args[1], resolved_args[2]))
        else:
            raise Exception(f"range() takes 1-3 arguments, got {len(resolved_args)}")

    def _exec_block(self, code_block: list):
        """Execute a list of IR nodes (used by for/while)."""
        for cmd_node in code_block:
            if not isinstance(cmd_node, dict) or "action" not in cmd_node:
                continue
            action = cmd_node["action"]
            if action in self.commands:
                try:
                    self.commands[action](cmd_node["data"])
                except ReturnSignal:
                    raise
                except Exception as e:
                    if debug:
                        traceback.print_exc()
                    print(f"[ERROR] Block execution error: {e}")
                    raise

    # ══════════════════════════════════════════════════════════
    #  Loop commands
    # ══════════════════════════════════════════════════════════

    def for_loop(self, data: list):
        if len(data) < 3:
            raise Exception("for_loop: not enough arguments (expected: iterator, list, code_block)")

        iter_name = data[0]["value"]
        list_name = data[1]["value"]

        # data[2] คือ list ของ IR nodes จาก collectcode
        raw_block  = data[2]
        code_block = raw_block if isinstance(raw_block, list) else data[2:]

        # ── parse iterable ──────────────────────────────────
        if "range(" in list_name:
            items = self._parse_range(list_name)
        else:
            list_value = self.resolve(list_name)
            if isinstance(list_value, str) and list_value in self.variable:
                list_value = self.variable[list_value]
            if isinstance(list_value, dict):
                items = list(list_value.values())
            elif isinstance(list_value, list):
                items = list_value
            else:
                items = list(str(list_value))

        if debug:
            print(f"[FOR]    iterator={iter_name}, items={items!r}, block_size={len(code_block)}")

        # ── backup iterator ─────────────────────────────────
        old_iter_value = self.variable.get(iter_name, None)

        # ── loop ────────────────────────────────────────────
        for item in items:
            self.variable[iter_name] = item
            self._exec_block(code_block)

        # ── restore / cleanup iterator ──────────────────────
        if old_iter_value is not None:
            self.variable[iter_name] = old_iter_value
        elif iter_name in self.variable:
            del self.variable[iter_name]

    def while_loop(self, data: list):
        if len(data) < 2:
            raise Exception("while_loop: not enough arguments (expected: condition, code_block)")

        # condition — collectexpr คืน dict {"equation": ..., "tokens": ...}
        cond_data = data[0]
        if isinstance(cond_data, dict) and "equation" in cond_data:
            condition_str = cond_data["equation"]
        elif isinstance(cond_data, dict):
            condition_str = str(cond_data.get("value", ""))
        else:
            condition_str = str(cond_data)

        # data[1] คือ list ของ IR nodes จาก collectcode
        raw_block  = data[1]
        code_block = raw_block if isinstance(raw_block, list) else data[1:]

        if debug:
            print(f"[WHILE]  condition={condition_str!r}, block_size={len(code_block)}")

        iteration      = 0
        max_iterations = 10000

        while iteration < max_iterations:
            # ── ประเมิน condition ────────────────────────────
            try:
                result  = self._safe_eval(condition_str)
                is_true = bool(result) and str(result).lower() not in ("false", "0", "")
            except Exception as e:
                print(f"[WARN] Condition evaluation error: {e}")
                break

            if not is_true:
                break

            self._exec_block(code_block)
            iteration += 1

        if iteration >= max_iterations:
            print(f"[WARN] While loop exceeded max iterations ({max_iterations})")

    # ══════════════════════════════════════════════════════════
    #  Utility
    # ══════════════════════════════════════════════════════════

    def analyze_variables(self, text: str) -> str:
        return " ".join(str(self.resolve(t)) for t in text.split())

    def resolve(self, name):
        """คืนค่าจาก variable → const → literal ตามลำดับ"""
        s = str(name)
        if s in self.variable:
            return self.variable[s]
        if s in self.const:
            return self.const[s]
        return s

    # ══════════════════════════════════════════════════════════
    #  Runner loop
    # ══════════════════════════════════════════════════════════

    def peek(self, k: int = 0):
        idx = self.pos + k
        return self.ir[idx] if idx < len(self.ir) else None

    def advance(self, k: int = 1):
        self.pos += k

    def run(self):
        while self.pos < len(self.ir):
            node   = self.peek()
            action = node["action"]
            if debug:
                print(f"[{self.pos}] → {action}  data={node['data']}")

            if action in self.commands:
                try:
                    self.commands[action](node["data"])
                except ReturnSignal:
                    raise
                except Exception as e:
                    if debug:
                        traceback.print_exc()
                    print(f"[ERROR] {e}  (line {node['line']}:{node['col']})")
            else:
                raise Exception(
                    f"Unknown command '{action}'  (line {node['line']}:{node['col']})"
                )
            self.advance()


# ══════════════════════════════════════════════════════════════
#  Entry point
# ══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    RULE_PATH    = "./SCrule.json"
    SETTING_PATH = "./setting.json"

    load_rule(RULE_PATH)
    args  = sys.argv
    debug = "-d" in args

    try:
        file_path = args[1]
    except IndexError:
        print("[CMD] Error: no script file specified")
        sys.exit(1)

    print("Reading settings...")
    with open(SETTING_PATH, encoding="utf-8") as f:
        setting: dict = json.load(f)

    for name, node in setting.items():
        if name == "setting":
            continue
        print("=" * 12, name, "=" * 12)
        print(f"  username = {node['username']}")
        print(f"  ip       = {node['ip']}")
        print(f"  type     = {node['type']}")
        print(f"  level    = {node['level']}")
        print(f"  password = {'########' if not show_pass else node['password']}")

    online_status = check_all_nodes(setting)

    ssh_map: dict = {}
    print("\nConnecting to nodes...")
    for name, node in setting.items():
        if name == "setting":
            continue

        if not online_status.get(name, False):
            print(f"  [!!] Skipping '{name}' - host is offline")
            continue

        try:
            ssh = pm.SSHClient()
            ssh.set_missing_host_key_policy(pm.AutoAddPolicy())

            connect_kwargs = dict(
                hostname = node["ip"],
                username = node["username"],
                password = node["password"],
            )
            if node.get("connect_mode") == "termux":
                connect_kwargs["port"] = 8022

            ssh.connect(**connect_kwargs)
            ch   = ssh.invoke_shell()
            sftp = ssh.open_sftp()

            recv_output(ch, timeout=5.0)

            ssh_map[name] = {
                "ssh"          : ssh,
                "ch"           : ch,
                "sftp"         : sftp,
                "ip"           : node["ip"],
                "username"     : node["username"],
                "password"     : node["password"],
                "level"        : node["level"],
                "type"         : node["type"],
                "os"           : node["os"],
                "connect_mode" : node.get("connect_mode", "ssh"),
            }
            print(f"  [OK] Connected: {name}")

        except Exception as e:
            if debug:
                traceback.print_exc()
            print(f"  [XX] Unable to connect '{name}': {e}")

    if not ssh_map:
        print("\n[WARN] No nodes connected — check your network or setting.json")

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            source = f.read()
        tokens = Lexer(source).run()
        if debug:
            print(f"\n[DEBUG] Tokens: {len(tokens)} total")
            for i, tok in enumerate(tokens[:10]):
                print(f"  {i}: {tok}")
        ir = Normalizer(tokens).parse()
        print("\n" + "=" * 12 + " RunTime " + "=" * 12)
        Execution(ir, ssh_map).run()

    except Exception as e:
        if debug:
            traceback.print_exc()
        print(f"[ERROR] {e}")
        disconnect_all(ssh_map, "\nDisconnecting all devices after error.")
        sys.exit(1)

    disconnect_all(ssh_map, "\nDisconnecting all devices after use.")