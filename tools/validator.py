#!/usr/bin/env python3
"""
Validator Tool - Phase 3: Architect (Layer 3)
Purpose: Validate generated Playwright code and report issues
Follows: architecture/conversion_logic.md
"""

import re
from typing import Dict, List, Any, Tuple


class PlaywrightCodeValidator:
    """Validates generated Playwright code for common issues"""

    def __init__(self):
        self.errors = []
        self.warnings = []
        self.suggestions = []

    def validate(self, playwright_code: str, converted_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate generated Playwright code

        Args:
            playwright_code: Generated Playwright test code
            converted_data: Conversion metadata

        Returns:
            Validation report with errors, warnings, and suggestions
        """
        lines = playwright_code.split("\n")

        # Run validation checks
        self._check_imports(playwright_code)
        self._check_async_await(playwright_code, lines)
        self._check_locators(playwright_code)
        self._check_selenium_remnants(playwright_code)
        self._check_best_practices(playwright_code)
        self._check_syntax_balance(playwright_code)

        # Generate report
        return {
            "status": "valid" if not self.errors else "invalid",
            "totalIssues": len(self.errors) + len(self.warnings),
            "errors": self.errors,
            "warnings": self.warnings,
            "suggestions": self.suggestions,
            "summary": self._generate_summary()
        }

    def _check_imports(self, code: str):
        """Check if proper imports are present"""
        if "import { test" not in code:
            self.errors.append("Missing required import: 'test' from @playwright/test")

        if "expect" not in code and "Assert" not in code:
            self.suggestions.append("Consider importing 'expect' for assertions")

    def _check_async_await(self, code: str, lines: List[str]):
        """Check for missing await keywords"""
        # Patterns that require await
        requires_await = [
            (r'page\.goto\(', "page.goto()"),
            (r'page\.click\(', "page.click()"),
            (r'page\.fill\(', "page.fill()"),
            (r'page\.type\(', "page.type()"),
            (r'page\.press\(', "page.press()"),
            (r'page\.waitFor', "page.waitFor"),
            (r'page\.screenshot\(', "page.screenshot()"),
            (r'\.click\(\)', ".click()"),
            (r'\.fill\(', ".fill()"),
            (r'\.type\(', ".type()"),
            (r'\.press\(', ".press()"),
            (r'\.textContent\(', ".textContent()"),
            (r'\.getAttribute\(', ".getAttribute()"),
            (r'\.isVisible\(', ".isVisible()"),
            (r'\.isEnabled\(', ".isEnabled()"),
            (r'\.isChecked\(', ".isChecked()"),
        ]

        for i, line in enumerate(lines, 1):
            line_stripped = line.strip()

            # Skip comments
            if line_stripped.startswith("//"):
                continue

            for pattern, method_name in requires_await:
                if re.search(pattern, line):
                    # Check if await is present
                    if not re.search(r'\bawait\s+', line):
                        self.warnings.append(
                            f"Line {i}: Missing 'await' before {method_name}: {line_stripped[:50]}"
                        )

    def _check_locators(self, code: str):
        """Check locator syntax"""
        # Check for Selenium By. patterns that shouldn't be there
        if re.search(r'By\.\w+\(', code):
            self.errors.append("Found Selenium 'By.' locator syntax - should be converted to Playwright locators")

        # Check for unconverted findElement
        if "findElement" in code:
            self.errors.append("Found unconverted 'findElement' - should use page.locator()")

        # Warn about XPath usage (Playwright prefers other selectors)
        xpath_count = len(re.findall(r'xpath=', code))
        if xpath_count > 0:
            self.suggestions.append(
                f"Found {xpath_count} XPath locator(s). Consider using CSS or text selectors for better reliability"
            )

    def _check_selenium_remnants(self, code: str):
        """Check for unconverted Selenium code"""
        selenium_patterns = [
            (r'\bWebDriver\b', "WebDriver"),
            (r'\bChromeDriver\b', "ChromeDriver"),
            (r'\bFirefoxDriver\b', "FirefoxDriver"),
            (r'\.sendKeys\(', ".sendKeys() - should be .fill()"),
            (r'\.getText\(', ".getText() - should be .textContent()"),
            (r'Thread\.sleep', "Thread.sleep - should be removed (auto-wait)"),
            (r'WebDriverWait', "WebDriverWait - should be removed (auto-wait)"),
        ]

        for pattern, issue in selenium_patterns:
            if re.search(pattern, code):
                self.warnings.append(f"Found unconverted Selenium code: {issue}")

    def _check_best_practices(self, code: str):
        """Check for Playwright best practices"""
        # Check for proper test structure
        if "test.describe" not in code:
            self.suggestions.append("Consider using test.describe() to group related tests")

        # Check for fixtures usage
        if re.search(r'test\([^)]*\)\s*=>\s*\{', code):
            if "{ page }" not in code:
                self.warnings.append("Test functions should use '{ page }' fixture instead of creating browser manually")

        # Check for hardcoded waits
        if re.search(r'setTimeout|sleep', code):
            self.warnings.append("Found hardcoded wait - Playwright has built-in auto-wait")

    def _check_syntax_balance(self, code: str):
        """Check for balanced brackets and parentheses"""
        # Count opening and closing brackets
        open_braces = code.count('{')
        close_braces = code.count('}')
        open_parens = code.count('(')
        close_parens = code.count(')')

        if open_braces != close_braces:
            self.errors.append(f"Unbalanced braces: {open_braces} opening, {close_braces} closing")

        if open_parens != close_parens:
            self.errors.append(f"Unbalanced parentheses: {open_parens} opening, {close_parens} closing")

    def _generate_summary(self) -> str:
        """Generate a summary message"""
        if not self.errors and not self.warnings:
            return "✅ Code validation passed with no issues"
        elif not self.errors:
            return f"⚠️ Code validation passed with {len(self.warnings)} warning(s)"
        else:
            return f"❌ Code validation failed with {len(self.errors)} error(s) and {len(self.warnings)} warning(s)"


def validate_playwright_code(playwright_code: str, converted_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convenience function to validate Playwright code

    Args:
        playwright_code: Generated Playwright test code
        converted_data: Conversion metadata

    Returns:
        Validation report
    """
    validator = PlaywrightCodeValidator()
    return validator.validate(playwright_code, converted_data)


if __name__ == "__main__":
    # Test validator
    import os
    import json
    import sys

    print("=" * 60)
    print("Validator Tool - Self Test")
    print("=" * 60)

    # Load generated code
    code_file = "../.tmp/generated_test.spec.js"
    converted_file = "../.tmp/converted_structure.json"

    if not os.path.exists(code_file) or not os.path.exists(converted_file):
        print("❌ Required files not found")
        sys.exit(1)

    with open(code_file, 'r') as f:
        playwright_code = f.read()

    with open(converted_file, 'r') as f:
        converted_data = json.load(f)

    print("\n🔍 Validating generated Playwright code...")
    validation_report = validate_playwright_code(playwright_code, converted_data)

    print(f"\n{validation_report['summary']}")
    print(f"\nTotal issues found: {validation_report['totalIssues']}")

    if validation_report['errors']:
        print(f"\n❌ Errors ({len(validation_report['errors'])}):")
        for error in validation_report['errors']:
            print(f"   - {error}")

    if validation_report['warnings']:
        print(f"\n⚠️  Warnings ({len(validation_report['warnings'])}):")
        for warning in validation_report['warnings']:
            print(f"   - {warning}")

    if validation_report['suggestions']:
        print(f"\n💡 Suggestions ({len(validation_report['suggestions'])}):")
        for suggestion in validation_report['suggestions']:
            print(f"   - {suggestion}")

    # Save validation report
    report_path = "../.tmp/validation_report.json"
    with open(report_path, 'w') as f:
        json.dump(validation_report, f, indent=2)

    print(f"\n💾 Validation report saved to: {report_path}")
    print("\n✅ Self-test complete!")
