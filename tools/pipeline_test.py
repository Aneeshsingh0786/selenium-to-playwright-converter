#!/usr/bin/env python3
"""
End-to-End Pipeline Test
Purpose: Test complete conversion flow from Java → Playwright
"""

import os
import sys
import json

# Import all tools
from java_parser import parse_java_file
from converter import convert_to_playwright
from generator import generate_playwright_code
from file_manager import PlaywrightProjectManager
from validator import validate_playwright_code


def run_pipeline_test():
    """Run complete end-to-end pipeline test"""
    print("=" * 70)
    print(" SELENIUM → PLAYWRIGHT CONVERSION PIPELINE - END-TO-END TEST")
    print("=" * 70)

    # Step 1: Read Java input
    print("\n[1/6] 📖 Reading Java Selenium test...")
    java_file = "../.tmp/sample_selenium_test.java"

    if not os.path.exists(java_file):
        print(f"❌ Sample file not found: {java_file}")
        return False

    with open(java_file, 'r') as f:
        java_code = f.read()

    print(f"✅ Read {len(java_code)} characters from {java_file}")
    print(f"   Preview: {java_code[:100]}...")

    # Step 2: Parse Java code
    print("\n[2/6] 🔍 Parsing Java code...")
    parsed_data = parse_java_file(java_code)

    if parsed_data["status"] != "success":
        print("❌ Parsing failed!")
        print(f"   Errors: {parsed_data.get('errors', [])}")
        return False

    print(f"✅ Parsed successfully")
    print(f"   Class: {parsed_data['className']}")
    print(f"   Methods: {len(parsed_data['methods'])}")
    print(f"   Selenium calls: {sum(len(m['seleniumCalls']) for m in parsed_data['methods'])}")

    # Step 3: Convert to Playwright structure
    print("\n[3/6] 🔄 Converting Selenium → Playwright...")
    converted_data = convert_to_playwright(parsed_data, "javascript")

    if converted_data["status"] != "success":
        print("❌ Conversion failed!")
        print(f"   Errors: {converted_data.get('errors', [])}")
        return False

    print(f"✅ Converted successfully")
    print(f"   Tests: {len(converted_data['testDescribe']['tests'])}")
    print(f"   Selenium calls converted: {converted_data['statistics']['seleniumCallsConverted']}")

    # Step 4: Generate Playwright code
    print("\n[4/6] 📝 Generating Playwright code...")
    playwright_code = generate_playwright_code(converted_data)

    print(f"✅ Generated {len(playwright_code.split(chr(10)))} lines of code")
    print(f"   Language: {converted_data['language']}")
    print(f"   Test framework: @playwright/test")

    # Step 5: Validate generated code
    print("\n[5/6] ✓ Validating generated code...")
    validation_report = validate_playwright_code(playwright_code, converted_data)

    print(f"   {validation_report['summary']}")
    if validation_report['errors']:
        print(f"   Errors: {len(validation_report['errors'])}")
        for error in validation_report['errors'][:3]:  # Show first 3
            print(f"     - {error}")

    if validation_report['warnings']:
        print(f"   Warnings: {len(validation_report['warnings'])}")
        for warning in validation_report['warnings'][:3]:  # Show first 3
            print(f"     - {warning}")

    # Step 6: Create project files
    print("\n[6/6] 📁 Creating Playwright project...")
    manager = PlaywrightProjectManager("../.tmp")
    result = manager.create_project(playwright_code, converted_data, "e2e_test_project")

    if result["status"] != "success":
        print(f"❌ Project creation failed: {result.get('error')}")
        return False

    print(f"✅ Project created at: {result['projectDir']}")
    print(f"   Files created: {len(result['createdFiles'])}")

    # Create zip
    zip_path = manager.create_zip()
    print(f"✅ Zip created: {zip_path}")

    # Final summary
    print("\n" + "=" * 70)
    print(" PIPELINE TEST SUMMARY")
    print("=" * 70)

    print("\n✅ All pipeline steps completed successfully!")

    print("\n📊 Conversion Statistics:")
    stats = converted_data['statistics']
    for key, value in stats.items():
        print(f"   {key}: {value}")

    print("\n📂 Generated Project Structure:")
    for filepath in result['createdFiles']:
        filename = os.path.relpath(filepath, result['projectDir'])
        print(f"   - {filename}")

    print("\n🚀 Next Steps:")
    print(f"   1. Extract: unzip {zip_path}")
    print(f"   2. Install: cd e2e_test_project && npm install")
    print(f"   3. Run: npm test")

    print("\n💡 Or use the created project directly:")
    print(f"   cd {result['projectDir']}")

    # Save final report
    final_report = {
        "pipelineStatus": "success",
        "javaInput": {
            "file": java_file,
            "characters": len(java_code),
            "className": parsed_data['className'],
            "methods": len(parsed_data['methods'])
        },
        "conversion": {
            "status": converted_data['status'],
            "language": converted_data['language'],
            "statistics": converted_data['statistics'],
            "warnings": converted_data.get('warnings', [])
        },
        "validation": {
            "status": validation_report['status'],
            "totalIssues": validation_report['totalIssues'],
            "errors": len(validation_report['errors']),
            "warnings": len(validation_report['warnings'])
        },
        "output": {
            "projectDir": result['projectDir'],
            "zipPath": zip_path,
            "filesCreated": len(result['createdFiles'])
        }
    }

    report_path = "../.tmp/pipeline_report.json"
    with open(report_path, 'w') as f:
        json.dump(final_report, f, indent=2)

    print(f"\n💾 Full pipeline report saved to: {report_path}")

    return True


if __name__ == "__main__":
    success = run_pipeline_test()

    if success:
        print("\n" + "=" * 70)
        print("🎉 END-TO-END PIPELINE TEST PASSED!")
        print("=" * 70)
        sys.exit(0)
    else:
        print("\n" + "=" * 70)
        print("❌ END-TO-END PIPELINE TEST FAILED")
        print("=" * 70)
        sys.exit(1)
