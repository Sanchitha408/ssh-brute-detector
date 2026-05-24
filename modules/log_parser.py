import re
from collections import Counter
from colorama import Fore, Style

def parse_auth_log(log_file="/var/log/auth.log"):
    failed_ips = []
    successful_ips = []
    usernames = []

    try:
        with open(log_file, 'r') as f:
            logs = f.readlines()
    except FileNotFoundError:
        print(f"{Fore.RED}[ERROR] Log file not found: {log_file}{Style.RESET_ALL}")
        return {}, {}, []
    except PermissionError:
        print(f"{Fore.RED}[ERROR] Permission denied. Run with sudo!{Style.RESET_ALL}")
        return {}, {}, []

    for line in logs:
        # Detect failed attempts
        failed_match = re.search(
            r'Failed password for (?:invalid user )?(\w+) from (\d+\.\d+\.\d+\.\d+)',
            line
        )
        if failed_match:
            username = failed_match.group(1)
            ip = failed_match.group(2)
            failed_ips.append(ip)
            usernames.append(username)

        # Detect successful logins
        success_match = re.search(
            r'Accepted password for (\w+) from (\d+\.\d+\.\d+\.\d+)',
            line
        )
        if success_match:
            ip = success_match.group(2)
            successful_ips.append(ip)

    failed_counts = Counter(failed_ips)
    success_counts = Counter(successful_ips)
    username_counts = Counter(usernames)

    return failed_counts, success_counts, username_counts
