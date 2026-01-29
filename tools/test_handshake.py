#!/usr/bin/env python3
"""
Handshake Test - Phase 2: Link (Connectivity)
Purpose: Verify file I/O and basic parsing capabilities
"""

import os
import sys
import re

def test_file_io():
    """Test 1: Verify we can read and write files"""
    print("=" * 60)
    print("TEST 1: File I/O Operations")
    print("=" * 60)

    # Read sample Java file
    sample_path = "../.tmp/sample_selenium_test.java"

    if not os.path.exists(sample_path):
        print("❌ FAILED: Sample file not found")
        return False

    try:
        with open(sample_path, 'r') as f:
            java_code = f.read()

        print(f"✅ Successfully read {len(java_code)} characters from sample file")
        print(f"   First 100 chars: {java_code[:100]}...")

        # Test write capability
        test_output_path = "../.tmp/test_output.txt"
        with open(test_output_path, 'w') as f:
            f.write("Handshake test successful")

        print(f"✅ Successfully wrote test file to {test_output_path}")

        # Cleanup
        os.remove(test_output_path)
        print("✅ Successfully cleaned up test file")

        return True

    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False


def test_basic_parsing():
    """Test 2: Verify we can extract basic patterns from Java code"""
    print("\n" + "=" * 60)
    print("TEST 2: Basic Java Pattern Extraction")
    print("=" * 60)

    sample_path = "../.tmp/sample_selenium_test.java"

    try:
        with open(sample_path, 'r') as f:
            java_code = f.read()

        # Extract class name
        class_pattern = r'public\s+class\s+(\w+)'
        class_match = re.search(class_pattern, java_code)

        if class_match:
            class_name = class_match.group(1)
            print(f"✅ Extracted class name: {class_name}")
        else:
            print("❌ FAILED: Could not extract class name")
            return False

        # Extract @Test methods
        test_pattern = r'@Test\s+public\s+void\s+(\w+)\s*\('
        test_methods = re.findall(test_pattern, java_code)

        if test_methods:
            print(f"✅ Found {len(test_methods)} @Test method(s): {', '.join(test_methods)}")
        else:
            print("❌ FAILED: Could not find @Test methods")
            return False

        # Extract Selenium API calls
        selenium_patterns = [
            (r'driver\.get\("([^"]+)"\)', 'driver.get()'),
            (r'driver\.findElement\(By\.(\w+)\("([^"]+)"\)\)', 'driver.findElement()'),
        ]

        for pattern, name in selenium_patterns:
            matches = re.findall(pattern, java_code)
            if matches:
                print(f"✅ Found {len(matches)} {name} call(s)")

        return True

    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False


def test_conversion_readiness():
    """Test 3: Verify we have all required directories"""
    print("\n" + "=" * 60)
    print("TEST 3: Directory Structure Verification")
    print("=" * 60)

    required_dirs = ['../architecture', '../tools', '../.tmp']
    all_exist = True

    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ Directory exists: {dir_path}")
        else:
            print(f"❌ Directory missing: {dir_path}")
            all_exist = False

    return all_exist


def main():
    """Run all handshake tests"""
    print("\n🚀 Starting Phase 2 Handshake Tests")
    print("Testing connectivity and basic capabilities\n")

    # Change to tools directory for consistent relative paths
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    results = []

    # Run tests
    results.append(("File I/O", test_file_io()))
    results.append(("Basic Parsing", test_basic_parsing()))
    results.append(("Directory Structure", test_conversion_readiness()))

    # Summary
    print("\n" + "=" * 60)
    print("HANDSHAKE TEST SUMMARY")
    print("=" * 60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")

    print(f"\nResult: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All handshake tests passed! Ready to build conversion tools.")
        return 0
    else:
        print("\n⚠️  Some tests failed. Fix issues before proceeding.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
