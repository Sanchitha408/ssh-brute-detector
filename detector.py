import time
import os
from colorama import Fore, Style, init
from modules.log_parser import parse_auth_log
from modules.ip_blocker import block_ip, get_blocked_ips
from modules.alerter import send_alert, get_alerts
from modules.reporter import save_report

init(autoreset=True)

BANNER = f"""
{Fore.RED}
 _____ _____ _____    ____  ____  _   _ _____ _____   
/  ___/  ___/  |  |  | __ )|  _ \| | | |_   _| ____|  
| |   | |   | .  |   |  _ \| |_) | | | | | | |  _|    
| |___| |___| |\  |   | |_) |  _ <| |_| | | | | |___   
\____/\____|_| \_|   |____/|_| \_\\___/  |_| |_____|  
                                                        
 ____  _____ _____ _____ ____ _____ ___  ____          
|  _ \| ____|_   _| ____/ ___|_   _/ _ \|  _ \         
| | | |  _|   | | |  _|| |     | || | | | |_) |        
| |_| | |___  | | | |__| |___  | || |_| |  _ <         
|____/|_____| |_| |_____\____| |_| \___/|_| \_|        
{Style.RESET_ALL}
{Fore.YELLOW}   ⚠️  For Educational & Authorized Use Only ⚠️{Style.RESET_ALL}
"""

THRESHOLD = 5

def display_summary(failed_counts, success_counts,
                    username_counts, blocked):

    print(f"\n{Fore.CYAN}{'='*55}")
    print(f"         ANALYSIS SUMMARY")
    print(f"{'='*55}{Style.RESET_ALL}")

    print(f"\n{Fore.RED}🔴 TOP ATTACKING IPs:{Style.RESET_ALL}")
    if failed_counts:
        for ip, count in failed_counts.most_common(10):
            bar = "█" * min(count, 30)
            status = f"{Fore.RED}[BLOCKED]{Style.RESET_ALL}" \
                     if ip in blocked else ""
            print(f"  {ip:20} {count:4} attempts  {bar} {status}")
    else:
        print(f"  {Fore.GREEN}No failed attempts found{Style.RESET_ALL}")

    print(f"\n{Fore.GREEN}🟢 SUCCESSFUL LOGINS:{Style.RESET_ALL}")
    if success_counts:
        for ip, count in success_counts.most_common(5):
            print(f"  {ip:20} {count:4} logins")
    else:
        print(f"  No successful logins found")

    print(f"\n{Fore.YELLOW}👤 TARGETED USERNAMES:{Style.RESET_ALL}")
    if username_counts:
        for user, count in username_counts.most_common(10):
            print(f"  {user:20} {count:4} attempts")
    else:
        print(f"  No usernames found")

def run_detector(log_file, auto_block):
    print(f"\n{Fore.YELLOW}[*] Analyzing: {log_file}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}[*] Threshold: {THRESHOLD} failed attempts{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}[*] Auto-block: {auto_block}{Style.RESET_ALL}\n")

    failed_counts, success_counts, username_counts = parse_auth_log(log_file)
    blocked = []

    for ip, count in failed_counts.items():
        if count >= THRESHOLD:
            send_alert(ip, count, THRESHOLD)
            if auto_block:
                if block_ip(ip):
                    blocked.append(ip)

    display_summary(failed_counts, success_counts,
                    username_counts, set(blocked))

    alerts = get_alerts()
    report = save_report(
        failed_counts,
        success_counts,
        username_counts,
        blocked,
        alerts
    )

    print(f"\n{Fore.CYAN}{'='*55}")
    print(f"  Total IPs analyzed  : {len(failed_counts)}")
    print(f"  IPs above threshold : {len(alerts)}")
    print(f"  IPs blocked         : {len(blocked)}")
    print(f"{'='*55}{Style.RESET_ALL}")

def main():
    print(BANNER)

    print(f"{Fore.CYAN}Select log file:{Style.RESET_ALL}")
    print(f"  1. /var/log/auth.log (default)")
    print(f"  2. Custom path")
    choice = input(f"\n{Fore.CYAN}Enter choice (1/2): {Style.RESET_ALL}").strip()

    if choice == "2":
        log_file = input("Enter log file path: ").strip()
    else:
        log_file = "/var/log/auth.log"

    auto_block = input(
        f"{Fore.CYAN}Auto-block attacking IPs? (y/n): {Style.RESET_ALL}"
    ).strip().lower() == 'y'

    run_detector(log_file, auto_block)

if __name__ == "__main__":
    main()
