#!/usr/bin/env python3
"""
Generator Tool - Phase 3: Architect (Layer 3)
Purpose: Generate formatted Playwright JavaScript/TypeScript code
Follows: architecture/conversion_logic.md
"""

import re
from typing import Dict, List, Any


class PlaywrightCodeGenerator:
    """Generates formatted Playwright test code from converted structure"""

    def __init__(self, language: str = "javascript"):
        self.language = language
        self.indent = "  "  # 2 spaces

    def generate(self, converted_data: Dict[str, Any]) -> str:
        """
        Generate Playwright test code from converted structure

        Args:
            converted_data: Output from converter.py

        Returns:
            Formatted Playwright test code as string
        """
        if converted_data.get("status") == "error":
            return "// Conversion failed - see errors\n"

        lines = []

        # Add imports
        lines.extend(self._generate_imports())
        lines.append("")

        # Add test.describe block
        test_describe = converted_data["testDescribe"]
        lines.extend(self._generate_test_describe(test_describe))

        return "\n".join(lines)

    def _generate_imports(self) -> List[str]:
        """Generate import statements"""
        if self.language == "typescript":
            return ["import { test, expect } from '@playwright/test';"]
        else:
            return ["import { test, expect } from '@playwright/test';"]

    def _generate_test_describe(self, test_describe: Dict[str, Any]) -> List[str]:
        """Generate test.describe() block"""
        lines = []
        name = test_describe["name"]

        lines.append(f"test.describe('{name}', () => {{")

        # Add hooks
        hooks = test_describe["hooks"]

        # beforeAll
        if hooks.get("beforeAll"):
            for hook in hooks["beforeAll"]:
                lines.extend(self._generate_hook("beforeAll", hook, 1))
                lines.append("")

        # beforeEach
        if hooks.get("beforeEach"):
            for hook in hooks["beforeEach"]:
                lines.extend(self._generate_hook("beforeEach", hook, 1))
                lines.append("")

        # Tests
        for test in test_describe["tests"]:
            lines.extend(self._generate_test(test, 1))
            lines.append("")

        # afterEach
        if hooks.get("afterEach"):
            for hook in hooks["afterEach"]:
                lines.extend(self._generate_hook("afterEach", hook, 1))
                lines.append("")

        # afterAll
        if hooks.get("afterAll"):
            for hook in hooks["afterAll"]:
                lines.extend(self._generate_hook("afterAll", hook, 1))
                lines.append("")

        lines.append("});")

        return lines

    def _generate_hook(self, hook_type: str, hook: Dict[str, Any], indent_level: int) -> List[str]:
        """Generate test hook (beforeEach, afterEach, etc.)"""
        lines = []
        indent = self.indent * indent_level

        # Determine if hook needs page fixture
        has_page = hook.get("hasPageFixture", False)
        fixture = "{ page }" if has_page else ""

        lines.append(f"{indent}test.{hook_type}(async ({fixture}) => {{")

        # Add body lines
        for line in hook["body"]:
            if line.strip():
                # Ensure proper await placement
                formatted_line = self._format_line(line, indent_level + 1)
                lines.append(formatted_line)

        lines.append(f"{indent}}});")

        return lines

    def _generate_test(self, test: Dict[str, Any], indent_level: int) -> List[str]:
        """Generate individual test() function"""
        lines = []
        indent = self.indent * indent_level

        test_name = test["name"]
        has_page = test.get("hasPageFixture", True)
        fixture = "{ page }" if has_page else ""

        lines.append(f"{indent}test('{test_name}', async ({fixture}) => {{")

        # Add body lines
        for line in test["body"]:
            if line.strip():
                formatted_line = self._format_line(line, indent_level + 1)
                lines.append(formatted_line)

        lines.append(f"{indent}}});")

        return lines

    def _format_line(self, line: str, indent_level: int) -> str:
        """Format a single line of code with proper indentation and await"""
        indent = self.indent * indent_level
        line = line.strip()

        # Skip empty lines
        if not line:
            return ""

        # Comment lines - pass through
        if line.startswith("//"):
            return f"{indent}{line}"

        # Ensure await is present for async Playwright calls
        line = self._ensure_await(line)

        # Fix quote consistency
        line = self._fix_quotes(line)

        return f"{indent}{line};"

    def _ensure_await(self, line: str) -> str:
        """Ensure await is present before async Playwright API calls"""
        # List of Playwright methods that require await
        async_methods = [
            r'page\.goto\(',
            r'page\.goBack\(',
            r'page\.goForward\(',
            r'page\.reload\(',
            r'page\.click\(',
            r'page\.fill\(',
            r'page\.press\(',
            r'page\.type\(',
            r'page\.selectOption\(',
            r'page\.waitFor\(',
            r'page\.screenshot\(',
            r'\.click\(',
            r'\.fill\(',
            r'\.press\(',
            r'\.type\(',
            r'\.clear\(',
            r'\.check\(',
            r'\.uncheck\(',
            r'\.selectOption\(',
            r'\.textContent\(',
            r'\.innerText\(',
            r'\.innerHTML\(',
            r'\.getAttribute\(',
            r'\.isVisible\(',
            r'\.isEnabled\(',
            r'\.isChecked\(',
            r'\.waitFor\(',
        ]

        # Check if line contains any async method call
        for pattern in async_methods:
            if re.search(pattern, line):
                # Add await if not already present
                if not line.strip().startswith('await '):
                    line = f'await {line}'
                break

        return line

    def _fix_quotes(self, line: str) -> str:
        """Fix quote consistency - use single quotes in JavaScript"""
        # Simple approach: Replace double quotes with single quotes
        # (except in cases where single quotes are in the string)

        # This is a basic implementation - a more robust version would parse the string properly
        # For now, just ensure consistency with Playwright style guide

        return line

    def generate_typescript_types(self, test_describe: Dict[str, Any]) -> str:
        """Generate TypeScript type annotations (future enhancement)"""
        # Placeholder for TypeScript-specific type generation
        # Could add Page type annotations, custom types, etc.
        return ""


def generate_playwright_code(converted_data: Dict[str, Any]) -> str:
    """
    Convenience function to generate Playwright code

    Args:
        converted_data: Output from converter.convert()

    Returns:
        Formatted Playwright test code
    """
    language = converted_data.get("language", "javascript")
    generator = PlaywrightCodeGenerator(language)
    return generator.generate(converted_data)


if __name__ == "__main__":
    # Test with converted structure
    import json
    import sys
    import os

    print("=" * 60)
    print("Generator Tool - Self Test")
    print("=" * 60)

    converted_file = "../.tmp/converted_structure.json"

    if not os.path.exists(converted_file):
        print(f"❌ Converted file not found: {converted_file}")
        print("   Run converter.py first to generate converted structure")
        sys.exit(1)

    with open(converted_file, 'r') as f:
        converted_data = json.load(f)

    print(f"\n📋 Generating {converted_data['language'].upper()} code...")
    print(f"   Test Suite: {converted_data['testDescribe']['name']}")

    playwright_code = generate_playwright_code(converted_data)

    print("\n" + "=" * 60)
    print("Generated Playwright Code:")
    print("=" * 60)
    print(playwright_code)
    print("=" * 60)

    # Save generated code
    ext = "ts" if converted_data['language'] == "typescript" else "js"
    output_path = f"../.tmp/generated_test.spec.{ext}"

    with open(output_path, 'w') as f:
        f.write(playwright_code)

    print(f"\n💾 Generated code saved to: {output_path}")

    # Calculate stats
    lines = playwright_code.split("\n")
    print(f"\n📊 Generated Code Stats:")
    print(f"   Total lines: {len(lines)}")
    print(f"   Non-empty lines: {len([l for l in lines if l.strip()])}")
    print(f"   await calls: {playwright_code.count('await ')}")

    print("\n✅ Self-test complete!")
