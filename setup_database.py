#!/usr/bin/env python
"""
Database Setup Script for Proplocator
This script helps resolve database structure issues.
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proplocator.settings')
django.setup()

from django.db import connection
from django.core.management import execute_from_command_line

def setup_database():
    print("=== Proplocator Database Setup ===")
    
    # Option 1: Drop and recreate database
    print("\nOption 1: Drop and recreate database (recommended)")
    print("This will delete all existing data and create a fresh database.")
    
    response = input("Do you want to drop and recreate the database? (y/n): ").strip().lower()
    
    if response == 'y':
        print("\nDropping existing database...")
        with connection.cursor() as cursor:
            cursor.execute("DROP SCHEMA public CASCADE;")
            cursor.execute("CREATE SCHEMA public;")
            cursor.execute("GRANT ALL ON SCHEMA public TO postgres;")
            cursor.execute("GRANT ALL ON SCHEMA public TO public;")
        
        print("Database dropped successfully!")
        print("\nNow run the following commands:")
        print("python manage.py migrate")
        print("python manage.py createsuperuser")
        
    else:
        print("\nOption 2: Try to fix existing database")
        print("This will attempt to fix the existing database structure.")
        
        try:
            # Try to run migrations
            execute_from_command_line(['manage.py', 'migrate', '--fake-initial'])
            print("Migrations applied successfully!")
            
            # Try to create superuser
            print("\nAttempting to create superuser...")
            execute_from_command_line(['manage.py', 'createsuperuser'])
            
        except Exception as e:
            print(f"Error: {e}")
            print("\nIt seems there are database structure issues.")
            print("Please try Option 1 (drop and recreate database).")

if __name__ == "__main__":
    setup_database()
