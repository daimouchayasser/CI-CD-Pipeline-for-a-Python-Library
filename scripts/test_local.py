#!/usr/bin/env python3
"""Local testing script for the sample Python library."""

import sys
import subprocess
from pathlib import Path


def run_command(command: str, description: str) -> bool:
    """Run a command and return True if successful."""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print("=" * 50)

    try:
        result = subprocess.run(
            command, shell=True, check=True, capture_output=True, text=True
        )
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        print(f"✅ {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - FAILED")
        print(f"Exit code: {e.returncode}")
        print(f"STDOUT: {e.stdout}")
        print(f"STDERR: {e.stderr}")
        return False


def main():
    """Run all local tests and checks."""
    print("🚀 Starting local CI/CD pipeline simulation...")

    # Change to project root directory
    project_root = Path(__file__).parent.parent
    import os

    os.chdir(project_root)

    success_count = 0
    total_tests = 0

    # Test commands
    commands = [
        ("python -m flake8 .", "Linting with flake8"),
        ("python -m mypy src/ --ignore-missing-imports", "Type checking with mypy"),
        ("python -m pytest tests/ -v", "Running unit tests"),
        (
            "python -m pytest tests/ --cov=src --cov-report=term-missing",
            "Running tests with coverage",
        ),
        ("python -m build", "Building source distribution"),
        ("python -m twine check dist/*", "Checking distribution"),
    ]

    for command, description in commands:
        total_tests += 1
        if run_command(command, description):
            success_count += 1

    # Summary
    print(f"\n{'='*50}")
    print("📊 SUMMARY")
    print("=" * 50)
    print(f"Tests passed: {success_count}/{total_tests}")

    if success_count == total_tests:
        print("🎉 All tests passed! Your code is ready for CI/CD.")
        return 0
    else:
        print("❌ Some tests failed. Please fix the issues before pushing.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
