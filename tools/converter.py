#!/usr/bin/env python3
"""
Converter Tool - Phase 3: Architect (Layer 3)
Purpose: Apply Selenium→Playwright conversion rules
Follows: architecture/conversion_logic.md
"""

import re
from typing import Dict, List, Any, Optional


class SeleniumToPlaywrightConverter:
    """Converts parsed Java Selenium code to Playwright structure"""

    # TestNG → Playwright Test annotation mapping
    ANNOTATION_MAP = {
        "Test": "test",
        "BeforeMethod": "beforeEach",
        "AfterMethod": "afterEach",
        "BeforeClass": "beforeAll",
        "AfterClass": "afterAll",
        "BeforeSuite": "beforeAll",  # No exact equivalent
        "AfterSuite": "afterAll",    # No exact equivalent
    }

    def __init__(self):
        self.warnings = []
        self.errors = []
        self.statistics = {
            "totalMethods": 0,
            "convertedMethods": 0,
            "skippedElements": 0,
            "seleniumCallsConverted": 0
        }

    def convert(self, parsed_data: Dict[str, Any], target_language: str = "javascript") -> Dict[str, Any]:
        """
        Convert parsed Java structure to Playwright structure

        Args:
            parsed_data: Output from java_parser.py
            target_language: 'javascript' or 'typescript'

        Returns:
            Playwright code structure ready for generation
        """
        if parsed_data.get("status") == "error":
            self.errors.append("Cannot convert - parser returned errors")
            return self._error_result()

        try:
            self.statistics["totalMethods"] = len(parsed_data.get("methods", []))

            result = {
                "status": "success",
                "language": target_language,
                "testDescribe": {
                    "name": parsed_data.get("className", "ConvertedTest"),
                    "tests": [],
                    "hooks": {
                        "beforeEach": [],
                        "afterEach": [],
                        "beforeAll": [],
                        "afterAll": []
                    }
                },
                "warnings": self.warnings,
                "errors": self.errors,
                "statistics": self.statistics
            }

            # Convert each method
            for method in parsed_data.get("methods", []):
                self._convert_method(method, result["testDescribe"], target_language)

            self.statistics["convertedMethods"] = len(result["testDescribe"]["tests"]) + \
                sum(len(hooks) for hooks in result["testDescribe"]["hooks"].values())

            return result

        except Exception as e:
            self.errors.append(f"Conversion error: {str(e)}")
            return self._error_result()

    def _convert_method(self, method: Dict[str, Any], test_describe: Dict[str, Any], language: str):
        """Convert a single Java method to Playwright structure"""
        annotation = method["annotation"]
        method_name = method["name"]
        method_body = method["body"]
        selenium_calls = method["seleniumCalls"]

        # Map annotation to Playwright structure
        if annotation == "Test":
            # Extract test name from annotation or use method name
            test_name = method.get("annotationAttributes", {}).get("description", method_name)

            test = {
                "name": test_name,
                "originalMethodName": method_name,
                "body": self._convert_method_body(method_body, selenium_calls, language),
                "hasPageFixture": True  # Most tests need page fixture
            }

            test_describe["tests"].append(test)

        elif annotation in ["BeforeMethod", "AfterMethod", "BeforeClass", "AfterClass"]:
            hook_type = self.ANNOTATION_MAP.get(annotation)

            if hook_type:
                hook = {
                    "originalMethodName": method_name,
                    "body": self._convert_method_body(method_body, selenium_calls, language),
                    "hasPageFixture": annotation in ["BeforeMethod", "AfterMethod"]
                }

                test_describe["hooks"][hook_type].append(hook)

        elif annotation == "DataProvider":
            self.warnings.append(f"@DataProvider method '{method_name}' requires manual conversion")
            self.statistics["skippedElements"] += 1

        else:
            self.warnings.append(f"Unknown annotation @{annotation} on method '{method_name}'")
            self.statistics["skippedElements"] += 1

    def _convert_method_body(self, body: str, selenium_calls: List[Dict], language: str) -> List[str]:
        """
        Convert method body from Java/Selenium to Playwright

        Returns list of Playwright code lines
        """
        playwright_lines = []
        current_body = body

        # Track variable assignments for chained operations
        element_vars = {}  # Maps Java variable names to Playwright locators

        # Process each Selenium call and replace with Playwright equivalent
        for call in selenium_calls:
            call_type = call["type"]
            raw_call = call["raw"]
            groups = call["groups"]

            playwright_code = self._convert_selenium_call(call_type, groups, element_vars, language)

            if playwright_code:
                # Replace in body (we'll parse line by line later)
                current_body = current_body.replace(raw_call, playwright_code)
                self.statistics["seleniumCallsConverted"] += 1

        # Split into lines and clean up
        lines = current_body.split(";")

        for line in lines:
            line = line.strip()

            if not line:
                continue

            # Skip driver initialization
            if re.search(r'(WebDriver|ChromeDriver|FirefoxDriver|EdgeDriver)\s+driver', line):
                playwright_lines.append("// Browser initialization handled by Playwright fixtures")
                continue

            # Skip System.setProperty for driver paths
            if "System.setProperty" in line and "webdriver" in line:
                continue

            # Skip explicit driver.quit() / driver.close()
            if re.search(r'driver\s*\.\s*(quit|close)\s*\(\s*\)', line):
                playwright_lines.append("// Browser cleanup handled by Playwright fixtures")
                continue

            # Skip WebDriverWait and Thread.sleep
            if "WebDriverWait" in line or "Thread.sleep" in line:
                playwright_lines.append("// Explicit wait removed - Playwright has auto-wait")
                continue

            # Add the line (might be already converted)
            if line:
                playwright_lines.append(line)

        return playwright_lines

    def _convert_selenium_call(self, call_type: str, groups: tuple, element_vars: Dict, language: str) -> Optional[str]:
        """Convert a single Selenium API call to Playwright equivalent"""

        if call_type == "driver.get":
            url = groups[0]
            return f'await page.goto(\'{url}\')'

        elif call_type == "driver.navigate":
            nav_method = groups[0]
            url = groups[1] if len(groups) > 1 and groups[1] else None

            if nav_method == "to" and url:
                return f'await page.goto(\'{url}\')'
            elif nav_method == "back":
                return 'await page.goBack()'
            elif nav_method == "forward":
                return 'await page.goForward()'
            elif nav_method == "refresh":
                return 'await page.reload()'

        elif call_type == "driver.findElement":
            by_type = groups[0]
            locator_value = groups[1]

            # Convert By.xxx to Playwright locator
            pw_locator = self._convert_locator(by_type, locator_value)
            return f'page.locator(\'{pw_locator}\')'

        elif call_type == "element.action":
            element_var = groups[0]
            action = groups[1] or groups[2]  # click/clear/submit or other methods
            action_args = groups[3] if len(groups) > 3 else ""

            # For chained calls like driver.findElement(...).click()
            if element_var == "driver":
                # This shouldn't happen if pattern matching is correct
                return None

            # Map action to Playwright
            if action == "click":
                return f'await {element_var}.click()'
            elif action == "clear":
                return f'await {element_var}.clear()'
            elif action == "submit":
                return f'await {element_var}.press(\'Enter\')'
            elif action == "sendKeys":
                # Extract text argument
                text_match = re.search(r'"([^"]+)"', action_args)
                text = text_match.group(1) if text_match else action_args
                return f'await {element_var}.fill(\'{text}\')'
            elif action == "getText":
                return f'await {element_var}.textContent()'
            elif action == "getAttribute":
                attr_match = re.search(r'"([^"]+)"', action_args)
                attr = attr_match.group(1) if attr_match else action_args
                return f'await {element_var}.getAttribute(\'{attr}\')'
            elif action == "isDisplayed":
                return f'await {element_var}.isVisible()'
            elif action == "isEnabled":
                return f'await {element_var}.isEnabled()'
            elif action == "isSelected":
                return f'await {element_var}.isChecked()'

        return None

    def _convert_locator(self, by_type: str, value: str) -> str:
        """Convert Selenium By.xxx locator to Playwright locator string"""
        locator_map = {
            "id": f"#{value}",
            "name": f"[name=\"{value}\"]",
            "className": f".{value}",
            "tagName": value,
            "linkText": f"text=\"{value}\"",
            "partialLinkText": f"text=/{value}/",
            "cssSelector": value,
            "xpath": f"xpath={value}"
        }

        playwright_locator = locator_map.get(by_type, value)

        if by_type not in locator_map:
            self.warnings.append(f"Unknown By type: {by_type}, using value as-is")

        return playwright_locator

    def _error_result(self) -> Dict[str, Any]:
        """Return error result structure"""
        return {
            "status": "error",
            "language": "unknown",
            "testDescribe": None,
            "warnings": self.warnings,
            "errors": self.errors,
            "statistics": self.statistics
        }


def convert_to_playwright(parsed_data: Dict[str, Any], target_language: str = "javascript") -> Dict[str, Any]:
    """
    Convenience function to convert parsed Selenium code to Playwright

    Args:
        parsed_data: Output from java_parser.parse()
        target_language: 'javascript' or 'typescript'

    Returns:
        Playwright structure ready for code generation
    """
    converter = SeleniumToPlaywrightConverter()
    return converter.convert(parsed_data, target_language)


if __name__ == "__main__":
    # Test with parsed output
    import json
    import sys
    import os

    print("=" * 60)
    print("Converter Tool - Self Test")
    print("=" * 60)

    parsed_file = "../.tmp/parsed_output.json"

    if not os.path.exists(parsed_file):
        print(f"❌ Parsed file not found: {parsed_file}")
        print("   Run java_parser.py first to generate parsed output")
        sys.exit(1)

    with open(parsed_file, 'r') as f:
        parsed_data = json.load(f)

    # Test JavaScript conversion
    print("\n📋 Converting to JavaScript...")
    js_result = convert_to_playwright(parsed_data, "javascript")

    print(f"✅ Conversion Status: {js_result['status']}")
    print(f"✅ Target Language: {js_result['language']}")
    print(f"✅ Test Suite: {js_result['testDescribe']['name']}")
    print(f"✅ Tests: {len(js_result['testDescribe']['tests'])}")
    print(f"✅ Hooks: beforeEach={len(js_result['testDescribe']['hooks']['beforeEach'])}, afterEach={len(js_result['testDescribe']['hooks']['afterEach'])}")

    print("\n📊 Statistics:")
    for key, value in js_result['statistics'].items():
        print(f"  {key}: {value}")

    if js_result['warnings']:
        print(f"\n⚠️  Warnings: {len(js_result['warnings'])}")
        for warning in js_result['warnings']:
            print(f"  - {warning}")

    # Save converted output
    output_path = "../.tmp/converted_structure.json"
    with open(output_path, 'w') as f:
        json.dump(js_result, f, indent=2)

    print(f"\n💾 Converted structure saved to: {output_path}")

    # Show a preview of converted test
    if js_result['testDescribe']['tests']:
        print("\n" + "=" * 60)
        print("Sample Converted Test Body:")
        print("=" * 60)
        test = js_result['testDescribe']['tests'][0]
        print(f"\ntest('{test['name']}', async ({{ page }}) => {{")
        for line in test['body']:
            if line.strip():
                print(f"  {line}")
        print("})")

    print("\n✅ Self-test complete!")
