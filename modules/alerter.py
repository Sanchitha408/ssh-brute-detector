from colorama import Fore, Style
from datetime import datetime

alerts = []

def send_alert(ip, count, threshold):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    alert = {
        "time"      : timestamp,
        "ip"        : ip,
        "attempts"  : count,
        "threshold" : threshold,
        "message"   : f"Brute force detected from {ip}"
    }
    alerts.append(alert)

    print(f"""
{Fore.RED}{'='*55}
⚠️  BRUTE FORCE ALERT!
{'='*55}
🕒 Time      : {timestamp}
🌐 IP        : {ip}
🔢 Attempts  : {count}
🚨 Threshold : {threshold}
{'='*55}{Style.RESET_ALL}
""")

def get_alerts():
    return alerts
