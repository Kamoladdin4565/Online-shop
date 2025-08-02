#!/usr/bin/env python3
"""
Quick setup script for Django Shop Project
"""

import os
import shutil
import subprocess
import sys

def run_command(command):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def create_env_file():
    """Create .env file from env.example"""
    if os.path.exists('env.example') and not os.path.exists('.env'):
        shutil.copy('env.example', '.env')
        print("✅ .env file created from env.example")
        return True
    elif os.path.exists('.env'):
        print("ℹ️  .env file already exists")
        return True
    else:
        print("❌ env.example file not found")
        return False

def install_requirements():
    """Install Python requirements"""
    if os.path.exists('requirements.txt'):
        success, output = run_command('pip install -r requirements.txt')
        if success:
            print("✅ Requirements installed successfully")
            return True
        else:
            print(f"❌ Failed to install requirements: {output}")
            return False
    else:
        print("❌ requirements.txt not found")
        return False

def run_migrations():
    """Run Django migrations"""
    success, output = run_command('python manage.py makemigrations')
    if success:
        print("✅ Migrations created")
    else:
        print(f"⚠️  Migration creation failed: {output}")
    
    success, output = run_command('python manage.py migrate')
    if success:
        print("✅ Migrations applied")
        return True
    else:
        print(f"❌ Migration application failed: {output}")
        return False

def main():
    print("🚀 Django Shop Project Quick Setup")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("❌ Please run this script from the project root directory (where manage.py is located)")
        sys.exit(1)
    
    # Create .env file
    print("\n1. Setting up environment variables...")
    create_env_file()
    
    # Install requirements
    print("\n2. Installing requirements...")
    install_requirements()
    
    # Run migrations
    print("\n3. Running database migrations...")
    run_migrations()
    
    print("\n" + "=" * 40)
    print("✅ Setup completed!")
    print("\nNext steps:")
    print("1. Edit .env file with your database credentials")
    print("2. Create superuser: python manage.py createsuperuser")
    print("3. Run server: python manage.py runserver")
    print("4. Visit: http://127.0.0.1:8000")

if __name__ == "__main__":
    main() 