#!/usr/bin/env python
"""
Database Setup Script for Proplocator
This script helps you configure the PostgreSQL database connection.
"""

import os
import sys

def setup_database():
    print("=== Proplocator Database Setup ===")
    print("Please provide your PostgreSQL connection details:")
    
    # Get database credentials
    db_name = input("Database name (default: test): ").strip() or "test"
    db_user = input("Database user (default: postgres): ").strip() or "postgres"
    db_password = input("Database password: admin123").strip()
    db_host = input("Database host (default: localhost): ").strip() or "localhost"
    db_port = input("Database port (default: 5432): ").strip() or "5432"
    
    # Create settings file
    settings_content = f'''# Database Configuration
DATABASE_NAME = "{db_name}"
DATABASE_USER = "{db_user}"
DATABASE_PASSWORD = "{db_password}"
DATABASE_HOST = "{db_host}"
DATABASE_PORT = "{db_port}"
'''
    
    # Write to .env file
    with open('.env', 'w') as f:
        f.write(settings_content)
    
    print("\nDatabase configuration saved to .env file")
    print("Please update your settings.py to use these credentials:")
    print("\nDATABASES = {")
    print("    'default': {")
    print("        'ENGINE': 'django.db.backends.postgresql',")
    print(f"        'NAME': '{db_name}',")
    print(f"        'USER': '{db_user}',")
    print(f"        'PASSWORD': '{db_password}',")
    print(f"        'HOST': '{db_host}',")
    print(f"        'PORT': '{db_port}',")
    print("    }")
    print("}")

if __name__ == "__main__":
    setup_database()
