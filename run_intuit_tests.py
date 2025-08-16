#!/usr/bin/env python3
"""
Test runner for Intuit QuickBooks login functionality
"""

import subprocess
import sys
import os

def run_intuit_tests():
    """Run the Intuit login tests"""
    print("🚀 Starting Intuit QuickBooks Login Tests...")
    print("=" * 50)
    
    # Set environment variables for test credentials (optional)
    # You can set these in your environment or modify them here
    if not os.getenv("INTUIT_USERNAME"):
        print("⚠️  INTUIT_USERNAME environment variable not set. Some tests may be skipped.")
    
    if not os.getenv("INTUIT_PASSWORD"):
        print("⚠️  INTUIT_PASSWORD environment variable not set. Some tests may be skipped.")
    
    # Run the specific Intuit login tests
    test_command = [
        "python", "-m", "pytest",
        "tests/SignIn/intuit_login.py",
        "-v",  # Verbose output
        "--headed"  # Run with browser visible
    ]
    
    try:
        result = subprocess.run(test_command, capture_output=False, text=True)
        
        if result.returncode == 0:
            print("\n✅ All Intuit login tests passed!")
        else:
            print(f"\n❌ Some tests failed with exit code: {result.returncode}")
            print("📁 Check the test_results_* folders for detailed DOM analysis and error information")
            
    except FileNotFoundError:
        print("❌ Error: pytest not found. Make sure you have pytest installed.")
        print("Install with: pip install pytest")
    except Exception as e:
        print(f"❌ Error running tests: {e}")

def run_specific_test(test_name):
    """Run a specific test by name"""
    print(f"🚀 Running specific test: {test_name}")
    print("=" * 50)
    
    test_command = [
        "python", "-m", "pytest",
        f"tests/SignIn/intuit_login.py::{test_name}",
        "-v",
        "--headed"
    ]
    
    try:
        result = subprocess.run(test_command, capture_output=False, text=True)
        
        if result.returncode == 0:
            print(f"\n✅ Test '{test_name}' passed!")
        else:
            print(f"\n❌ Test '{test_name}' failed!")
            
    except Exception as e:
        print(f"❌ Error running test: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Run specific test
        test_name = sys.argv[1]
        run_specific_test(test_name)
    else:
        # Run all Intuit tests
        run_intuit_tests()
