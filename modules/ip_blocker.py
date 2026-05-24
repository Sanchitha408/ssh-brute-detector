import subprocess
from colorama import Fore, Style

blocked_ips = set()

def block_ip(ip):
    if ip in blocked_ips:
        print(f"{Fore.YELLOW}[ALREADY BLOCKED] {ip}{Style.RESET_ALL}")
        return False

    try:
        subprocess.run(
            ["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"],
            check=True,
            capture_output=True
        )
        blocked_ips.add(ip)
        print(f"{Fore.RED}[BLOCKED] {ip} has been blocked!{Style.RESET_ALL}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"{Fore.YELLOW}[ERROR] Could not block {ip}: {e}{Style.RESET_ALL}")
        return False
    except FileNotFoundError:
        print(f"{Fore.YELLOW}[WARNING] iptables not found — skipping block{Style.RESET_ALL}")
        return False

def unblock_ip(ip):
    try:
        subprocess.run(
            ["iptables", "-D", "INPUT", "-s", ip, "-j", "DROP"],
            check=True,
            capture_output=True
        )
        blocked_ips.discard(ip)
        print(f"{Fore.GREEN}[UNBLOCKED] {ip}{Style.RESET_ALL}")
        return True
    except subprocess.CalledProcessError:
        print(f"{Fore.YELLOW}[ERROR] Could not unblock {ip}{Style.RESET_ALL}")
        return False

def get_blocked_ips():
    return list(blocked_ips)
