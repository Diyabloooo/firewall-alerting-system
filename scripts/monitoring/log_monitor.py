import time
import random
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from app import app, db, Alert

def generate_alert():
    """Generate random security alerts"""
    threats = [
        {"title": "Brute Force Attack", "desc": "Multiple login failures detected", "severity": "High"},
        {"title": "SQL Injection Attempt", "desc": "Malicious SQL detected in request", "severity": "Critical"},
        {"title": "Suspicious File Upload", "desc": "Potentially malicious file uploaded", "severity": "Medium"},
        {"title": "Unusual Traffic Pattern", "desc": "Abnormal network activity detected", "severity": "Low"},
        {"title": "Malware Signature Match", "desc": "Known malware pattern identified", "severity": "Critical"}
    ]
    
    ips = ["192.168.1.100", "10.0.0.50", "203.0.113.1", "172.16.0.10", "198.51.100.5"]
    
    threat = random.choice(threats)
    ip = random.choice(ips)
    
    with app.app_context():
        alert = Alert(
            title=threat["title"],
            description=threat["desc"],
            severity=threat["severity"],
            source_ip=ip,
            acknowledged=False
        )
        db.session.add(alert)
        db.session.commit()
        print(f"[{datetime.now()}] Alert generated: {threat['title']} from {ip}")

def main():
    print("Starting log monitor simulation...")
    print("Press Ctrl+C to stop")
    
    try:
        while True:
            # Generate alert every 30-60 seconds
            time.sleep(random.randint(30, 60))
            generate_alert()
    except KeyboardInterrupt:
        print("\nLog monitor stopped.")

if __name__ == "__main__":
    main()