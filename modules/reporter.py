import json
import os
from datetime import datetime
from colorama import Fore, Style

def save_report(failed_counts, success_counts,
                username_counts, blocked_ips, alerts):

    os.makedirs("reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename  = f"reports/report_{timestamp}.json"

    report = {
        "scan_time"       : timestamp,
        "summary": {
            "total_failed_ips"    : len(failed_counts),
            "total_blocked_ips"   : len(blocked_ips),
            "total_alerts"        : len(alerts),
        },
        "failed_attempts" : dict(failed_counts),
        "successful_logins": dict(success_counts),
        "targeted_usernames": dict(username_counts),
        "blocked_ips"     : blocked_ips,
        "alerts"          : alerts,
    }

    with open(filename, 'w') as f:
        json.dump(report, f, indent=4)

    print(f"\n{Fore.GREEN}[+] Report saved: {filename}{Style.RESET_ALL}")
    return filename
