#!/usr/bin/env python3
"""
Java Parser Tool - Phase 3: Architect (Layer 3)
Purpose: Extract Java code structure and Selenium API calls
Follows: architecture/conversion_logic.md
"""

import re
import json
from typing import Dict, List, Optional, Any


class JavaParser:
    """Regex-based Java parser for Selenium TestNG tests"""

    def __init__(self):
        self.warnings = []
        self.errors = []

    def parse(self, java_code: str) -> Dict[str, Any]:
        """
        Parse Java code and extract structured data

        Args:
            java_code: String containing Java Selenium TestNG test code

        Returns:
            Dict with extracted structure (AST-like representation)
        """
        if not java_code or not java_code.strip():
            self.errors.append("Empty or invalid Java code provided")
            return self._error_result("Empty input")

        try:
            result = {
                "status": "success",
                "className": self._extract_class_name(java_code),
                "imports": self._extract_imports(java_code),
                "fields": self._extract_fields(java_code),
                "methods": self._extract_methods(java_code),
                "warnings": self.warnings,
                "errors": self.errors
            }

            if not result["className"]:
                self.warnings.append("No public class found in Java code")

            return result

        except Exception as e:
            self.errors.append(f"Parse error: {str(e)}")
            return self._error_result(str(e))

    def _extract_class_name(self, code: str) -> Optional[str]:
        """Extract public class name"""
        pattern = r'public\s+class\s+(\w+)'
        match = re.search(pattern, code)
        return match.group(1) if match else None

    def _extract_imports(self, code: str) -> List[str]:
        """Extract all import statements"""
        pattern = r'import\s+([\w.]+);'
        return re.findall(pattern, code)

    def _extract_fields(self, code: str) -> List[Dict[str, str]]:
        """Extract class-level fields (e.g., WebDriver driver)"""
        fields = []

        # Pattern: private/public Type fieldName;
        pattern = r'(private|public|protected)?\s*(\w+(?:<\w+>)?)\s+(\w+)\s*;'

        # Only extract within class body, not in methods
        # Simple heuristic: look for fields before first method
        class_body_match = re.search(r'public\s+class\s+\w+\s*\{(.*?)(?:@\w+|public|private)', code, re.DOTALL)

        if class_body_match:
            class_header = class_body_match.group(1)
            for match in re.finditer(pattern, class_header):
                visibility = match.group(1) or "package"
                field_type = match.group(2)
                field_name = match.group(3)

                fields.append({
                    "visibility": visibility,
                    "type": field_type,
                    "name": field_name
                })

        return fields

    def _extract_methods(self, code: str) -> List[Dict[str, Any]]:
        """Extract all methods with their annotations and bodies"""
        methods = []

        # Pattern to find methods with annotations
        # Matches: @Annotation(optional) public/private void methodName() { ... }
        method_pattern = r'(@\w+(?:\([^)]*\))?)\s*(public|private|protected)?\s*(?:static\s+)?(?:void|[\w<>]+)\s+(\w+)\s*\([^)]*\)\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}'

        for match in re.finditer(method_pattern, code, re.DOTALL):
            annotation = match.group(1)
            visibility = match.group(2) or "package"
            method_name = match.group(3)
            method_body = match.group(4)

            # Extract annotation type and attributes
            annotation_type, annotation_attrs = self._parse_annotation(annotation)

            # Extract Selenium API calls from method body
            selenium_calls = self._extract_selenium_calls(method_body)

            methods.append({
                "annotation": annotation_type,
                "annotationAttributes": annotation_attrs,
                "visibility": visibility,
                "name": method_name,
                "body": method_body.strip(),
                "seleniumCalls": selenium_calls
            })

        return methods

    def _parse_annotation(self, annotation: str) -> tuple:
        """Parse annotation into type and attributes"""
        # @Test(description="foo", priority=1) -> ("Test", {"description": "foo", "priority": "1"})
        match = re.match(r'@(\w+)(?:\(([^)]*)\))?', annotation)

        if not match:
            return (annotation, {})

        ann_type = match.group(1)
        ann_params = match.group(2)

        attributes = {}
        if ann_params:
            # Parse key=value pairs
            param_pattern = r'(\w+)\s*=\s*"([^"]+)"|(\w+)\s*=\s*(\d+)'
            for param_match in re.finditer(param_pattern, ann_params):
                if param_match.group(1):  # String value
                    attributes[param_match.group(1)] = param_match.group(2)
                elif param_match.group(3):  # Numeric value
                    attributes[param_match.group(3)] = param_match.group(4)

        return (ann_type, attributes)

    def _extract_selenium_calls(self, method_body: str) -> List[Dict[str, Any]]:
        """Extract Selenium WebDriver API calls from method body"""
        calls = []

        # Define patterns for common Selenium calls
        patterns = {
            "driver.get": r'driver\.get\s*\(\s*"([^"]+)"\s*\)',
            "driver.navigate": r'driver\.navigate\(\)\.(\w+)\s*\(\s*(?:"([^"]+)")?\s*\)',
            "driver.findElement": r'driver\.findElement\s*\(\s*By\.(\w+)\s*\(\s*"([^"]+)"\s*\)\s*\)',
            "element.action": r'(\w+)\.(?:(click|clear|submit)|sendKeys|getText|getAttribute|isDisplayed|isEnabled|isSelected)\s*\(([^)]*)\)',
            "driver.quit": r'driver\.(quit|close)\s*\(\s*\)',
            "WebDriverWait": r'new\s+WebDriverWait\s*\(\s*driver\s*,\s*(\d+)\s*\)',
            "Thread.sleep": r'Thread\.sleep\s*\(\s*(\d+)\s*\)',
        }

        for call_type, pattern in patterns.items():
            for match in re.finditer(pattern, method_body):
                call_data = {
                    "type": call_type,
                    "raw": match.group(0),
                    "groups": match.groups()
                }
                calls.append(call_data)

        return calls

    def _error_result(self, message: str) -> Dict[str, Any]:
        """Return error result structure"""
        return {
            "status": "error",
            "className": None,
            "imports": [],
            "fields": [],
            "methods": [],
            "warnings": self.warnings,
            "errors": self.errors if self.errors else [message]
        }


def parse_java_file(java_code: str) -> Dict[str, Any]:
    """
    Convenience function to parse Java code

    Args:
        java_code: String containing Java source code

    Returns:
        Parsed structure as dictionary
    """
    parser = JavaParser()
    return parser.parse(java_code)


if __name__ == "__main__":
    # Test with sample file
    import sys
    import os

    print("=" * 60)
    print("Java Parser Tool - Self Test")
    print("=" * 60)

    sample_path = "../.tmp/sample_selenium_test.java"

    if not os.path.exists(sample_path):
        print(f"❌ Sample file not found: {sample_path}")
        sys.exit(1)

    with open(sample_path, 'r') as f:
        java_code = f.read()

    result = parse_java_file(java_code)

    print(f"\n✅ Parse Status: {result['status']}")
    print(f"✅ Class Name: {result['className']}")
    print(f"✅ Imports: {len(result['imports'])} found")
    print(f"✅ Fields: {len(result['fields'])} found")
    print(f"✅ Methods: {len(result['methods'])} found")

    print("\n" + "=" * 60)
    print("Methods Detail:")
    print("=" * 60)

    for method in result['methods']:
        print(f"\n@{method['annotation']} {method['name']}()")
        print(f"  Selenium calls: {len(method['seleniumCalls'])}")
        for call in method['seleniumCalls']:
            print(f"    - {call['type']}: {call['raw'][:50]}...")

    if result['warnings']:
        print(f"\n⚠️  Warnings: {len(result['warnings'])}")
        for warning in result['warnings']:
            print(f"  - {warning}")

    if result['errors']:
        print(f"\n❌ Errors: {len(result['errors'])}")
        for error in result['errors']:
            print(f"  - {error}")

    # Save parsed output for inspection
    output_path = "../.tmp/parsed_output.json"
    with open(output_path, 'w') as f:
        json.dump(result, f, indent=2)

    print(f"\n💾 Full parsed output saved to: {output_path}")
    print("\n✅ Self-test complete!")
