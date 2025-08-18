#!/usr/bin/env python3
"""
Automated commit and push script for Plooto Python test automation project.
This script helps maintain consistent commit messages and workflow.
"""

import subprocess
import sys
import os
from datetime import datetime

def run_command(command, capture_output=True):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=capture_output, text=True)
        return result
    except Exception as e:
        print(f"❌ Error running command '{command}': {e}")
        return None

def get_commit_type():
    """Get commit type from user"""
    print("\n🎯 Select commit type:")
    print("1. 🎯 FEATURE - New functionality")
    print("2. 🐛 FIX - Bug fixes")
    print("3. 🔧 REFACTOR - Code improvements")
    print("4. 📚 DOCS - Documentation updates")
    print("5. 🧪 TEST - Test-related changes")
    print("6. ✅ SUCCESS - Successful implementations")
    print("7. ❌ ISSUE - Issues found or resolved")
    print("8. 🚨 HOTFIX - Critical fixes")
    
    while True:
        choice = input("\nEnter choice (1-8): ").strip()
        commit_types = {
            "1": "🎯 FEATURE",
            "2": "🐛 FIX", 
            "3": "🔧 REFACTOR",
            "4": "📚 DOCS",
            "5": "🧪 TEST",
            "6": "✅ SUCCESS",
            "7": "❌ ISSUE",
            "8": "🚨 HOTFIX"
        }
        if choice in commit_types:
            return commit_types[choice]
        print("❌ Invalid choice. Please enter 1-8.")

def get_commit_description():
    """Get commit description from user"""
    print("\n📝 Enter commit description:")
    description = input("Description: ").strip()
    if not description:
        print("❌ Description cannot be empty!")
        return get_commit_description()
    return description

def get_issue_number():
    """Get issue number from user (optional)"""
    issue = input("\n🔗 Issue number (optional, e.g., #123): ").strip()
    if issue and not issue.startswith('#'):
        issue = f"#{issue}"
    return issue

def get_additional_details():
    """Get additional details for commit message"""
    print("\n📋 Additional details (optional, press Enter twice to finish):")
    details = []
    while True:
        detail = input("Detail: ").strip()
        if not detail:
            break
        details.append(f"- {detail}")
    return details

def build_commit_message(commit_type, description, issue_number, details):
    """Build the complete commit message"""
    message = f"{commit_type}: {description}"
    
    if issue_number:
        message += f" {issue_number}"
    
    if details:
        message += "\n\n" + "\n".join(details)
    
    return message

def check_git_status():
    """Check git status and show what will be committed"""
    result = run_command("git status --porcelain")
    if result and result.returncode == 0:
        if result.stdout.strip():
            print("\n📋 Files to be committed:")
            for line in result.stdout.strip().split('\n'):
                if line.strip():
                    status = line[:2]
                    filename = line[3:]
                    print(f"  {status} {filename}")
            return True
        else:
            print("❌ No changes to commit!")
            return False
    return False

def main():
    """Main function"""
    print("🚀 Plooto Python Test Automation - Commit & Push Tool")
    print("=" * 60)
    
    # Check if we're in a git repository
    if not os.path.exists('.git'):
        print("❌ Not in a git repository!")
        sys.exit(1)
    
    # Check git status
    if not check_git_status():
        sys.exit(1)
    
    # Get commit information
    commit_type = get_commit_type()
    description = get_commit_description()
    issue_number = get_issue_number()
    details = get_additional_details()
    
    # Build commit message
    commit_message = build_commit_message(commit_type, description, issue_number, details)
    
    # Show preview
    print("\n📝 Commit message preview:")
    print("-" * 40)
    print(commit_message)
    print("-" * 40)
    
    # Confirm
    confirm = input("\n✅ Proceed with commit? (y/N): ").strip().lower()
    if confirm not in ['y', 'yes']:
        print("❌ Commit cancelled.")
        sys.exit(0)
    
    # Add all changes
    print("\n📦 Adding files...")
    result = run_command("git add .")
    if not result or result.returncode != 0:
        print("❌ Failed to add files!")
        sys.exit(1)
    
    # Commit
    print("💾 Committing changes...")
    result = run_command(f'git commit -m "{commit_message}"')
    if not result or result.returncode != 0:
        print("❌ Failed to commit!")
        sys.exit(1)
    
    # Push
    print("🚀 Pushing to GitHub...")
    result = run_command("git push origin main")
    if not result or result.returncode != 0:
        print("❌ Failed to push!")
        sys.exit(1)
    
    print("\n✅ Successfully committed and pushed!")
    print(f"📅 Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Show recent commits
    print("\n📜 Recent commits:")
    result = run_command("git log --oneline -3")
    if result and result.returncode == 0:
        print(result.stdout)

if __name__ == "__main__":
    main()
