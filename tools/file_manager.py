#!/usr/bin/env python3
"""
File Manager Tool - Phase 3: Architect (Layer 3)
Purpose: Create output directory structure and project files
Follows: architecture/conversion_logic.md
"""

import os
import json
import zipfile
from typing import Dict, List, Any, Optional
from datetime import datetime


class PlaywrightProjectManager:
    """Manages output directory structure and Playwright project files"""

    def __init__(self, output_base_dir: str = "../output"):
        self.output_base_dir = output_base_dir
        self.project_dir = None
        self.created_files = []

    def create_project(self, test_code: str, converted_data: Dict[str, Any], project_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Create complete Playwright project structure

        Args:
            test_code: Generated Playwright test code
            converted_data: Conversion metadata
            project_name: Optional project name (default: timestamp-based)

        Returns:
            Dict with project info and created files
        """
        if not project_name:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            project_name = f"playwright_project_{timestamp}"

        self.project_dir = os.path.join(self.output_base_dir, project_name)

        try:
            # Create directory structure
            self._create_directory_structure()

            # Create test file
            language = converted_data.get("language", "javascript")
            ext = "ts" if language == "typescript" else "js"
            test_filename = f"{converted_data['testDescribe']['name']}.spec.{ext}"

            self._write_test_file(test_filename, test_code)

            # Create package.json
            self._create_package_json(project_name, language)

            # Create playwright.config
            self._create_playwright_config(language)

            # Create README
            self._create_readme(converted_data, test_filename)

            # Create .gitignore
            self._create_gitignore()

            # Create conversion report
            self._create_conversion_report(converted_data)

            return {
                "status": "success",
                "projectDir": self.project_dir,
                "createdFiles": self.created_files,
                "zipPath": None  # Will be set if zip is created
            }

        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "projectDir": self.project_dir,
                "createdFiles": self.created_files
            }

    def _create_directory_structure(self):
        """Create Playwright project directory structure"""
        dirs_to_create = [
            self.project_dir,
            os.path.join(self.project_dir, "tests"),
            os.path.join(self.project_dir, "test-results"),
            os.path.join(self.project_dir, "playwright-report"),
        ]

        for dir_path in dirs_to_create:
            os.makedirs(dir_path, exist_ok=True)

    def _write_test_file(self, filename: str, content: str):
        """Write test file to tests/ directory"""
        filepath = os.path.join(self.project_dir, "tests", filename)

        with open(filepath, 'w') as f:
            f.write(content)

        self.created_files.append(filepath)

    def _create_package_json(self, project_name: str, language: str):
        """Create package.json for the Playwright project"""
        package_json = {
            "name": project_name.replace("_", "-"),
            "version": "1.0.0",
            "description": "Playwright tests converted from Selenium Java TestNG",
            "main": "index.js",
            "scripts": {
                "test": "playwright test",
                "test:headed": "playwright test --headed",
                "test:debug": "playwright test --debug",
                "test:ui": "playwright test --ui",
                "report": "playwright show-report"
            },
            "keywords": ["playwright", "testing", "e2e"],
            "author": "",
            "license": "MIT",
            "devDependencies": {
                "@playwright/test": "^1.40.0"
            }
        }

        if language == "typescript":
            package_json["devDependencies"]["@types/node"] = "^20.0.0"
            package_json["devDependencies"]["typescript"] = "^5.0.0"

        filepath = os.path.join(self.project_dir, "package.json")

        with open(filepath, 'w') as f:
            json.dump(package_json, f, indent=2)

        self.created_files.append(filepath)

    def _create_playwright_config(self, language: str):
        """Create playwright.config.js or playwright.config.ts"""
        ext = "ts" if language == "typescript" else "js"

        config_content = f"""import {{ defineConfig, devices }} from '@playwright/test';

export default defineConfig({{
  testDir: './tests',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: 'html',

  use: {{
    baseURL: 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
  }},

  projects: [
    {{
      name: 'chromium',
      use: {{ ...devices['Desktop Chrome'] }},
    }},

    {{
      name: 'firefox',
      use: {{ ...devices['Desktop Firefox'] }},
    }},

    {{
      name: 'webkit',
      use: {{ ...devices['Desktop Safari'] }},
    }},
  ],
}});
"""

        filepath = os.path.join(self.project_dir, f"playwright.config.{ext}")

        with open(filepath, 'w') as f:
            f.write(config_content)

        self.created_files.append(filepath)

    def _create_readme(self, converted_data: Dict[str, Any], test_filename: str):
        """Create README.md with project info"""
        stats = converted_data.get("statistics", {})
        warnings = converted_data.get("warnings", [])

        readme_content = f"""# Playwright Test Project

**Converted from:** Selenium Java TestNG
**Conversion Date:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Test File:** `tests/{test_filename}`

## Conversion Statistics

- Total methods: {stats.get('totalMethods', 0)}
- Converted methods: {stats.get('convertedMethods', 0)}
- Selenium calls converted: {stats.get('seleniumCallsConverted', 0)}
- Skipped elements: {stats.get('skippedElements', 0)}

"""

        if warnings:
            readme_content += "\n## Warnings\n\n"
            for warning in warnings:
                readme_content += f"- {warning}\n"

        readme_content += """
## Installation

```bash
npm install
```

## Running Tests

```bash
# Run all tests
npm test

# Run tests in headed mode (see browser)
npm run test:headed

# Run tests in debug mode
npm run test:debug

# Run tests in UI mode
npm run test:ui

# Show HTML report
npm run report
```

## Project Structure

```
.
├── tests/              # Test files
├── test-results/       # Test execution results
├── playwright-report/  # HTML reports
├── playwright.config.js # Playwright configuration
└── package.json        # Project dependencies
```

## Documentation

- [Playwright Documentation](https://playwright.dev)
- [Best Practices](https://playwright.dev/docs/best-practices)
- [API Reference](https://playwright.dev/docs/api/class-test)

## Notes

This project was automatically converted from Selenium Java to Playwright.
Please review the converted tests and adjust as needed for your specific use case.
"""

        filepath = os.path.join(self.project_dir, "README.md")

        with open(filepath, 'w') as f:
            f.write(readme_content)

        self.created_files.append(filepath)

    def _create_gitignore(self):
        """Create .gitignore for Playwright project"""
        gitignore_content = """# Dependencies
node_modules/

# Test Results
test-results/
playwright-report/
playwright/.cache/

# Environment
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
npm-debug.log*
"""

        filepath = os.path.join(self.project_dir, ".gitignore")

        with open(filepath, 'w') as f:
            f.write(gitignore_content)

        self.created_files.append(filepath)

    def _create_conversion_report(self, converted_data: Dict[str, Any]):
        """Create detailed conversion report"""
        report = {
            "conversionDate": datetime.now().isoformat(),
            "status": converted_data.get("status"),
            "language": converted_data.get("language"),
            "statistics": converted_data.get("statistics"),
            "warnings": converted_data.get("warnings", []),
            "errors": converted_data.get("errors", []),
            "testSuite": {
                "name": converted_data["testDescribe"]["name"],
                "testsCount": len(converted_data["testDescribe"]["tests"]),
                "hooksCount": sum(len(hooks) for hooks in converted_data["testDescribe"]["hooks"].values())
            }
        }

        filepath = os.path.join(self.project_dir, "conversion-report.json")

        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2)

        self.created_files.append(filepath)

    def create_zip(self, zip_path: Optional[str] = None) -> str:
        """
        Create a zip file of the project

        Args:
            zip_path: Optional custom zip path

        Returns:
            Path to created zip file
        """
        if not self.project_dir or not os.path.exists(self.project_dir):
            raise ValueError("Project directory not created yet")

        if not zip_path:
            zip_path = f"{self.project_dir}.zip"

        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(self.project_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, os.path.dirname(self.project_dir))
                    zipf.write(file_path, arcname)

        return zip_path


if __name__ == "__main__":
    # Test file manager
    import json
    import sys

    print("=" * 60)
    print("File Manager Tool - Self Test")
    print("=" * 60)

    # Load generated code and conversion data
    code_file = "../.tmp/generated_test.spec.js"
    converted_file = "../.tmp/converted_structure.json"

    if not os.path.exists(code_file) or not os.path.exists(converted_file):
        print("❌ Required files not found")
        print(f"   Looking for: {code_file}")
        print(f"   Looking for: {converted_file}")
        sys.exit(1)

    with open(code_file, 'r') as f:
        test_code = f.read()

    with open(converted_file, 'r') as f:
        converted_data = json.load(f)

    # Create project
    print("\n📁 Creating Playwright project...")
    manager = PlaywrightProjectManager("../.tmp")
    result = manager.create_project(test_code, converted_data, "test_project")

    if result["status"] == "success":
        print(f"✅ Project created at: {result['projectDir']}")
        print(f"✅ Files created: {len(result['createdFiles'])}")

        print("\n📄 Created files:")
        for filepath in result['createdFiles']:
            filename = os.path.basename(filepath)
            print(f"   - {filename}")

        # Create zip
        print("\n📦 Creating zip file...")
        zip_path = manager.create_zip()
        print(f"✅ Zip created: {zip_path}")

        print("\n✅ Self-test complete!")
        print(f"\n💡 To use the project:")
        print(f"   1. cd {result['projectDir']}")
        print(f"   2. npm install")
        print(f"   3. npm test")

    else:
        print(f"❌ Project creation failed: {result.get('error')}")
        sys.exit(1)
