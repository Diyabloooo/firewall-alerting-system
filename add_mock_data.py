from app import app, db, Alert, FirewallRule
from datetime import datetime, timedelta
import random

def add_mock_data():
    with app.app_context():
        # Sample alerts
        alerts = [
            {"title": "Suspicious Login Attempt", "description": "Multiple failed login attempts from IP", "severity": "High", "source_ip": "192.168.1.100"},
            {"title": "Port Scan Detected", "description": "Port scanning activity detected", "severity": "Medium", "source_ip": "10.0.0.50"},
            {"title": "DDoS Attack Blocked", "description": "High volume traffic blocked", "severity": "Critical", "source_ip": "203.0.113.1"},
            {"title": "Malware Communication", "description": "Outbound connection to known malware C&C", "severity": "High", "source_ip": "192.168.1.75"},
            {"title": "Unauthorized Access", "description": "Access attempt to restricted resource", "severity": "Medium", "source_ip": "172.16.0.10"}
        ]
        
        # Sample firewall rules
        rules = [
            {"name": "Block Malicious IPs", "source": "203.0.113.0/24", "destination": "any", "port": "any", "protocol": "TCP", "action": "BLOCK"},
            {"name": "Allow HTTP Traffic", "source": "any", "destination": "192.168.1.0/24", "port": "80", "protocol": "TCP", "action": "ALLOW"},
            {"name": "Allow HTTPS Traffic", "source": "any", "destination": "192.168.1.0/24", "port": "443", "protocol": "TCP", "action": "ALLOW"},
            {"name": "Block SSH External", "source": "!192.168.1.0/24", "destination": "any", "port": "22", "protocol": "TCP", "action": "BLOCK"},
            {"name": "Allow DNS", "source": "192.168.1.0/24", "destination": "any", "port": "53", "protocol": "UDP", "action": "ALLOW"}
        ]
        
        # Add alerts
        for i, alert_data in enumerate(alerts):
            alert = Alert(
                title=alert_data["title"],
                description=alert_data["description"],
                severity=alert_data["severity"],
                source_ip=alert_data["source_ip"],
                timestamp=datetime.utcnow() - timedelta(hours=random.randint(1, 24)),
                acknowledged=i % 3 == 0  # Some acknowledged
            )
            db.session.add(alert)
        
        # Add rules
        for rule_data in rules:
            rule = FirewallRule(
                name=rule_data["name"],
                source=rule_data["source"],
                destination=rule_data["destination"],
                port=rule_data["port"],
                protocol=rule_data["protocol"],
                action=rule_data["action"],
                enabled=True
            )
            db.session.add(rule)
        
        db.session.commit()
        print("Mock data added successfully!")

if __name__ == "__main__":
    add_mock_data()