#!/usr/bin/env python3
"""
Installation and Setup Script for Firewall Alerting System
"""

import os
import sys
import subprocess
import sqlite3
from pathlib import Path

def run_command(command, description):
    """Run a system command with error handling"""
    print(f"[INFO] {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"[SUCCESS] {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def create_virtual_environment():
    """Create Python virtual environment"""
    if not os.path.exists('venv'):
        return run_command('python -m venv venv', 'Creating virtual environment')
    else:
        print("[SUCCESS] Virtual environment already exists")
        return True

def install_dependencies():
    """Install Python dependencies"""
    activate_cmd = 'venv\\Scripts\\activate' if os.name == 'nt' else 'source venv/bin/activate'
    pip_cmd = 'venv\\Scripts\\pip' if os.name == 'nt' else 'venv/bin/pip'
    
    return run_command(f'{pip_cmd} install -r requirements.txt', 'Installing dependencies')

def setup_database():
    """Initialize SQLite database"""
    print("[INFO] Setting up database...")
    try:
        # Create database directory if it doesn't exist
        os.makedirs('database', exist_ok=True)
        
        # Initialize database
        conn = sqlite3.connect('firewall_system.db')
        cursor = conn.cursor()
        
        # Create tables (basic structure)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username VARCHAR(80) UNIQUE NOT NULL,
                email VARCHAR(120) UNIQUE NOT NULL,
                password_hash VARCHAR(120) NOT NULL,
                is_admin BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alert (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title VARCHAR(200) NOT NULL,
                description TEXT NOT NULL,
                severity VARCHAR(20) NOT NULL,
                source_ip VARCHAR(45),
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                acknowledged BOOLEAN DEFAULT 0,
                acknowledged_by INTEGER,
                FOREIGN KEY (acknowledged_by) REFERENCES user (id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS firewall_rule (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name VARCHAR(100) NOT NULL,
                source VARCHAR(100),
                destination VARCHAR(100),
                port VARCHAR(20),
                protocol VARCHAR(10),
                action VARCHAR(10) NOT NULL,
                enabled BOOLEAN DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        print("[SUCCESS] Database setup completed")
        return True
    except Exception as e:
        print(f"[ERROR] Database setup failed: {e}")
        return False

def create_env_file():
    """Create .env file with default configuration"""
    env_content = """# Firewall Alerting System Configuration
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URL=sqlite:///firewall_system.db
FLASK_ENV=development
FLASK_DEBUG=True

# Email Configuration (SendGrid)
SENDGRID_API_KEY=your-sendgrid-api-key
FROM_EMAIL=alerts@yourcompany.com

# SMS Configuration (Twilio)
TWILIO_ACCOUNT_SID=your-twilio-account-sid
TWILIO_AUTH_TOKEN=your-twilio-auth-token
TWILIO_PHONE_NUMBER=your-twilio-phone-number

# Firewall Configuration
PFSENSE_HOST=192.168.1.1
PFSENSE_USERNAME=admin
PFSENSE_PASSWORD=your-pfsense-password
"""
    
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write(env_content)
        print("[SUCCESS] Created .env configuration file")
    else:
        print("[SUCCESS] .env file already exists")
    return True

def main():
    """Main installation process"""
    print("Starting Firewall Alerting System Installation")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("[ERROR] Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"[SUCCESS] Python {sys.version.split()[0]} detected")
    
    # Installation steps
    steps = [
        create_virtual_environment,
        install_dependencies,
        setup_database,
        create_env_file
    ]
    
    for step in steps:
        if not step():
            print("[ERROR] Installation failed. Please check the errors above.")
            sys.exit(1)
    
    print("\n" + "=" * 50)
    print("[SUCCESS] Installation completed successfully!")
    print("\nNext steps:")
    print("1. Activate virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. Configure .env file with your settings")
    print("3. Run the application: python app.py")
    print("4. Open browser to: http://localhost:5000")
    print("5. Login with: admin / admin123")

if __name__ == "__main__":
    main()