# 🚀 Selenium Java → Playwright JavaScript/TypeScript Converter

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)](https://flask.palletsprojects.com/)
[![GitHub Stars](https://img.shields.io/github/stars/Aneeshsingh0786/selenium-to-playwright-converter?style=social)](https://github.com/Aneeshsingh0786/selenium-to-playwright-converter)

A complete, production-ready web application that automatically converts **TestNG Selenium Java** tests into modern **Playwright JavaScript/TypeScript** tests. Built following the **B.L.A.S.T. Protocol** for deterministic, self-healing automation.

---

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Conversion Flow](#-conversion-flow)
- [Quick Start](#-quick-start)
- [Usage Examples](#-usage-examples)
- [Conversion Mappings](#-conversion-mappings)
- [Project Structure](#-project-structure)
- [API Documentation](#-api-documentation)
- [Development](#-development)
- [Testing](#-testing)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

### 🎯 Core Features
- ✅ **Complete TestNG → Playwright Conversion**
  - Annotations (`@Test`, `@BeforeMethod`, etc.)
  - Selenium WebDriver API calls
  - Locator strategies (By.id, xpath, cssSelector, etc.)
  - Explicit and implicit waits (automatically removed)
  - Browser initialization and cleanup

- 🎨 **Modern Web Interface**
  - Dual code editors with syntax highlighting (CodeMirror)
  - Real-time conversion with loading indicators
  - Language selector (JavaScript/TypeScript)
  - One-click copy to clipboard
  - Download complete project as ZIP

- 📦 **Complete Project Generation**
  - Ready-to-run Playwright test files
  - `package.json` with all dependencies
  - `playwright.config.js` with best practices
  - Comprehensive README with instructions
  - `.gitignore` for version control

- 🔍 **Smart Validation & Reporting**
  - Automatic code validation
  - Detailed conversion statistics
  - Warning detection for potential issues
  - Best practice suggestions

---

## 🏗️ Architecture

### System Architecture Diagram

```mermaid
graph TB
    subgraph "UI Layer"
        A[Web Browser] --> B[HTML/CSS/JS Interface]
        B --> C[CodeMirror Editors]
    end

    subgraph "API Layer"
        D[Flask REST API]
        D --> E[/api/convert]
        D --> F[/api/download]
        D --> G[/api/health]
    end

    subgraph "Conversion Pipeline - Layer 3 Tools"
        H[Java Parser]
        I[Converter Engine]
        J[Code Generator]
        K[File Manager]
        L[Validator]

        H -->|AST JSON| I
        I -->|Playwright Structure| J
        J -->|Generated Code| K
        J -->|Generated Code| L
        K -->|Project Files| M[ZIP Output]
    end

    subgraph "Architecture Layer - SOPs"
        N[conversion_logic.md]
        N -.->|Guides| I
    end

    B -->|POST Request| E
    E --> H
    L --> E
    M --> F
    F --> B

    style A fill:#e1f5ff
    style D fill:#fff4e1
    style H fill:#e7f5e7
    style I fill:#e7f5e7
    style J fill:#e7f5e7
    style K fill:#e7f5e7
    style L fill:#e7f5e7
    style N fill:#ffe7f5
```

### A.N.T. 3-Layer Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   LAYER 1: ARCHITECTURE                      │
│                                                              │
│  📋 architecture/conversion_logic.md                        │
│  • Conversion rules and mappings                            │
│  • Edge case handling                                       │
│  • Self-annealing guidelines                                │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   LAYER 2: NAVIGATION                        │
│                                                              │
│  🔀 server.py (Flask API)                                   │
│  • Routes requests to appropriate tools                     │
│  • Orchestrates conversion pipeline                         │
│  • Handles errors and responses                             │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   LAYER 3: TOOLS                             │
│                                                              │
│  ⚙️ Deterministic Conversion Tools:                         │
│  1. java_parser.py    → Parse Java code structure          │
│  2. converter.py      → Apply conversion rules              │
│  3. generator.py      → Generate Playwright code            │
│  4. file_manager.py   → Create project structure            │
│  5. validator.py      → Validate and report issues          │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 Conversion Flow

### Detailed Conversion Pipeline

```mermaid
flowchart LR
    A[Java Selenium Code] --> B{Java Parser}
    B --> C[Extract Class Info]
    B --> D[Extract Methods]
    B --> E[Extract Selenium Calls]

    C --> F[AST JSON]
    D --> F
    E --> F

    F --> G{Converter Engine}
    G --> H[Map TestNG Annotations]
    G --> I[Convert Selenium API]
    G --> J[Transform Locators]
    G --> K[Add async/await]

    H --> L[Playwright Structure]
    I --> L
    J --> L
    K --> L

    L --> M{Code Generator}
    M --> N[Generate Imports]
    M --> O[Create test.describe]
    M --> P[Generate test functions]
    M --> Q[Format & Indent]

    N --> R[Playwright Code]
    O --> R
    P --> R
    Q --> R

    R --> S{Validator}
    S --> T[Check Syntax]
    S --> U[Detect Issues]
    S --> V[Generate Warnings]

    R --> W{File Manager}
    T --> W
    U --> W
    V --> W

    W --> X[Create package.json]
    W --> Y[Create playwright.config]
    W --> Z[Create README]
    W --> AA[Generate .gitignore]

    X --> AB[Complete Project ZIP]
    Y --> AB
    Z --> AB
    AA --> AB

    style A fill:#ffe6e6
    style F fill:#e6f3ff
    style L fill:#e6ffe6
    style R fill:#fff9e6
    style AB fill:#f0e6ff
```

### Step-by-Step Process

```
1. INPUT
   ├─ User pastes Selenium Java TestNG code
   └─ Selects target language (JS/TS)

2. PARSING (java_parser.py)
   ├─ Extract class name
   ├─ Identify @Test, @BeforeMethod, @AfterMethod annotations
   ├─ Find all Selenium API calls (driver.get, findElement, etc.)
   └─ Generate Abstract Syntax Tree (AST) JSON

3. CONVERSION (converter.py)
   ├─ Map TestNG annotations → Playwright test structure
   ├─ Convert Selenium API → Playwright API
   ├─ Transform locators (By.id → '#id', xpath → 'xpath=...')
   ├─ Remove explicit waits (WebDriverWait, Thread.sleep)
   └─ Add async/await keywords

4. GENERATION (generator.py)
   ├─ Generate import statements
   ├─ Create test.describe() blocks
   ├─ Generate test() functions with fixtures
   ├─ Format with proper indentation
   └─ Add necessary comments

5. VALIDATION (validator.py)
   ├─ Check for missing 'await' keywords
   ├─ Detect unconverted Selenium patterns
   ├─ Validate syntax balance (brackets, parentheses)
   └─ Generate warnings and suggestions

6. PROJECT CREATION (file_manager.py)
   ├─ Create tests/ directory with converted test files
   ├─ Generate package.json with dependencies
   ├─ Create playwright.config.js with best practices
   ├─ Generate README with instructions
   └─ Package everything as downloadable ZIP

7. OUTPUT
   ├─ Display converted code in UI
   ├─ Show conversion statistics
   ├─ List warnings/errors
   └─ Enable project download
```

---

## 🚀 Quick Start

### Prerequisites
- **Python 3.8+** installed
- **pip** package manager
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Aneeshsingh0786/selenium-to-playwright-converter.git

# 2. Navigate to project directory
cd selenium-to-playwright-converter

# 3. Run the quick start script
./start_server.sh
```

Or manually:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install flask flask-cors

# Run the server
python server.py
```

### Access the Application

Open your browser and navigate to:
```
http://localhost:5000
```

The web interface will automatically load with a sample Selenium test ready to convert!

---

## 📖 Usage Examples

### Example 1: Simple Login Test

**Input (Selenium Java TestNG):**

```java
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.testng.annotations.Test;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.AfterMethod;

public class LoginTest {
    private WebDriver driver;

    @BeforeMethod
    public void setUp() {
        driver = new ChromeDriver();
    }

    @Test
    public void testValidLogin() {
        driver.get("https://example.com/login");
        driver.findElement(By.id("username")).sendKeys("testuser");
        driver.findElement(By.id("password")).sendKeys("password123");
        driver.findElement(By.cssSelector("button[type='submit']")).click();
    }

    @AfterMethod
    public void tearDown() {
        driver.quit();
    }
}
```

**Output (Playwright JavaScript):**

```javascript
import { test, expect } from '@playwright/test';

test.describe('LoginTest', () => {
  test.beforeEach(async ({ page }) => {
    // Browser initialization handled by Playwright fixtures
  });

  test('testValidLogin', async ({ page }) => {
    await page.goto('https://example.com/login');
    await page.locator('#username').fill('testuser');
    await page.locator('#password').fill('password123');
    await page.locator('button[type="submit"]').click();
  });

  test.afterEach(async ({ page }) => {
    // Browser cleanup handled by Playwright fixtures
  });
});
```

### Example 2: Using Different Locator Strategies

**Input:**
```java
@Test
public void testLocators() {
    driver.findElement(By.id("submit-btn")).click();
    driver.findElement(By.name("email")).sendKeys("test@example.com");
    driver.findElement(By.className("header")).getText();
    driver.findElement(By.xpath("//div[@id='content']")).isDisplayed();
    driver.findElement(By.linkText("Click Here")).click();
}
```

**Output:**
```javascript
test('testLocators', async ({ page }) => {
  await page.locator('#submit-btn').click();
  await page.locator('[name="email"]').fill('test@example.com');
  await page.locator('.header').textContent();
  await page.locator('xpath=//div[@id="content"]').isVisible();
  await page.locator('text="Click Here"').click();
});
```

---

## 🎯 Conversion Mappings

### TestNG → Playwright Test Framework

| TestNG Annotation | Playwright Equivalent | Notes |
|-------------------|----------------------|-------|
| `@Test` | `test('name', async ({ page }) => {})` | Method name becomes test name |
| `@Test(description="...")` | `test('description', async ({ page }) => {})` | Uses description if provided |
| `@BeforeMethod` | `test.beforeEach(async ({ page }) => {})` | Runs before each test |
| `@AfterMethod` | `test.afterEach(async ({ page }) => {})` | Runs after each test |
| `@BeforeClass` | `test.beforeAll(async () => {})` | Runs once before all tests |
| `@AfterClass` | `test.afterAll(async () => {})` | Runs once after all tests |
| `@DataProvider` | `// Manual conversion needed` | Requires manual intervention |

### Selenium API → Playwright API

#### Navigation

| Selenium | Playwright | Description |
|----------|-----------|-------------|
| `driver.get("url")` | `await page.goto('url')` | Navigate to URL |
| `driver.navigate().to("url")` | `await page.goto('url')` | Navigate to URL |
| `driver.navigate().back()` | `await page.goBack()` | Go back |
| `driver.navigate().forward()` | `await page.goForward()` | Go forward |
| `driver.navigate().refresh()` | `await page.reload()` | Reload page |

#### Locators

| Selenium | Playwright | Example |
|----------|-----------|---------|
| `By.id("x")` | `'#x'` | CSS selector |
| `By.name("x")` | `'[name="x"]'` | Attribute selector |
| `By.className("x")` | `'.x'` | CSS class selector |
| `By.tagName("x")` | `'x'` | Tag selector |
| `By.linkText("x")` | `'text="x"'` | Exact text match |
| `By.partialLinkText("x")` | `'text=/x/'` | Partial text (regex) |
| `By.cssSelector("x")` | `'x'` | Direct CSS selector |
| `By.xpath("x")` | `'xpath=x'` | XPath with prefix |

#### Element Interactions

| Selenium | Playwright | Notes |
|----------|-----------|-------|
| `element.click()` | `await element.click()` | Click element |
| `element.sendKeys("text")` | `await element.fill('text')` | Fill input field |
| `element.clear()` | `await element.clear()` | Clear input |
| `element.submit()` | `await element.press('Enter')` | Submit form |
| `element.getText()` | `await element.textContent()` | Get text |
| `element.getAttribute("attr")` | `await element.getAttribute('attr')` | Get attribute |
| `element.isDisplayed()` | `await element.isVisible()` | Check visibility |
| `element.isEnabled()` | `await element.isEnabled()` | Check if enabled |
| `element.isSelected()` | `await element.isChecked()` | Check if selected |

#### Waits (Auto-removed)

| Selenium | Playwright | Notes |
|----------|-----------|-------|
| `new WebDriverWait(driver, 10)` | `// Auto-wait enabled` | Removed - Playwright auto-waits |
| `Thread.sleep(1000)` | `// Removed` | Explicit waits removed |
| `implicitlyWait(10)` | `// Auto-wait enabled` | Built-in to Playwright |

---

## 📂 Project Structure

```
selenium-to-playwright-converter/
│
├── 📋 README.md                    ← You are here
├── 📜 LICENSE                      ← MIT License
├── 🚀 start_server.sh              ← Quick start script
├── 🐍 server.py                    ← Flask API server
├── 📦 requirements.txt             ← Python dependencies
├── 🔧 .gitignore                   ← Git ignore rules
│
├── 📘 B.L.A.S.T.md                 ← B.L.A.S.T. Protocol guide
├── 📊 gemini.md                    ← Project constitution
├── 📝 task_plan.md                 ← Implementation roadmap
├── 📈 progress.md                  ← Development log
├── 🔍 findings.md                  ← Research & discoveries
│
├── 🏗️ architecture/                ← Layer 1: SOPs
│   └── conversion_logic.md        ← Conversion rules (277 lines)
│
├── ⚙️ tools/                       ← Layer 3: Conversion tools
│   ├── java_parser.py             ← Parse Java code (312 lines)
│   ├── converter.py               ← Apply conversion rules (274 lines)
│   ├── generator.py               ← Generate Playwright code (229 lines)
│   ├── file_manager.py            ← Create project structure (339 lines)
│   ├── validator.py               ← Validate output (229 lines)
│   ├── test_handshake.py          ← Phase 2 connectivity tests
│   └── pipeline_test.py           ← End-to-end integration test
│
├── 🎨 ui/                          ← Web interface
│   ├── index.html                 ← Main UI (124 lines)
│   ├── style.css                  ← Styling (450 lines)
│   └── app.js                     ← Client logic (282 lines)
│
├── 🗂️ .tmp/                        ← Temporary files (gitignored)
└── 🐍 venv/                        ← Virtual environment (gitignored)
```

**Total:** ~4,500 lines of production code

---

## 🔌 API Documentation

### Endpoints

#### `POST /api/convert`

Convert Selenium Java code to Playwright.

**Request:**
```json
{
  "javaCode": "public class Test { @Test public void test() { ... } }",
  "language": "javascript"  // or "typescript"
}
```

**Response:**
```json
{
  "status": "success",
  "playwrightCode": "import { test } from '@playwright/test'...",
  "language": "javascript",
  "statistics": {
    "totalMethods": 3,
    "convertedMethods": 3,
    "seleniumCallsConverted": 5,
    "skippedElements": 0
  },
  "warnings": [],
  "errors": []
}
```

#### `POST /api/download`

Download complete Playwright project as ZIP.

**Request:** Same as conversion response

**Response:** ZIP file download

#### `GET /api/health`

Health check endpoint.

**Response:**
```json
{
  "status": "ok",
  "service": "Selenium to Playwright Converter",
  "version": "1.0.0"
}
```

---

## 🧪 Testing

### Run All Tests

```bash
cd tools

# Run end-to-end pipeline test
python3 pipeline_test.py

# Run individual tool tests
python3 java_parser.py
python3 converter.py
python3 generator.py
python3 file_manager.py
python3 validator.py

# Run connectivity tests
python3 test_handshake.py
```

### Test Results

All tests pass successfully:
- ✅ Handshake Tests: 3/3 passed
- ✅ Parser Test: Extracts classes, methods, Selenium calls
- ✅ Converter Test: Converts 3 methods, 4 Selenium calls
- ✅ Generator Test: Generates formatted code
- ✅ File Manager Test: Creates 6 project files + ZIP
- ✅ Validator Test: Detects issues and warnings
- ✅ End-to-End Pipeline: Complete conversion successful

---

## 👥 Contributing

Contributions are welcome! This project follows the **B.L.A.S.T. Protocol**.

### How to Contribute

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Update the SOP first** (`architecture/conversion_logic.md`)
4. **Implement the feature** in the appropriate tool
5. **Add tests** for your changes
6. **Commit your changes** (`git commit -m 'Add amazing feature'`)
7. **Push to the branch** (`git push origin feature/amazing-feature`)
8. **Open a Pull Request**

### Development Guidelines

When making changes:
1. **Update architecture/conversion_logic.md FIRST** (Layer 1)
2. Update the tool implementation (Layer 3)
3. Run tests to verify (`python3 pipeline_test.py`)
4. Update documentation

### Areas for Contribution

- 🆕 Add support for JUnit (in addition to TestNG)
- 🔧 Improve chained method call handling
- 🌐 Add more locator strategy conversions
- 📝 Improve TypeScript type generation
- 🎨 Enhance UI/UX
- 📚 Add more examples and tutorials
- 🐛 Fix bugs and edge cases

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Built with the **B.L.A.S.T. Protocol** (Blueprint, Link, Architect, Stylize, Trigger)
- Powered by [Playwright](https://playwright.dev) - Modern web testing framework
- Syntax highlighting by [CodeMirror](https://codemirror.net)
- UI styling inspired by modern development tools

---

## 🔗 Resources

### Playwright Documentation
- [Playwright Official Docs](https://playwright.dev/docs/intro)
- [Playwright API Reference](https://playwright.dev/docs/api/class-test)
- [Playwright Best Practices](https://playwright.dev/docs/best-practices)

### Selenium Documentation
- [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/)
- [TestNG Documentation](https://testng.org/doc/documentation-main.html)

### Migration Guides
- [Migrating from Selenium to Playwright](https://playwright.dev/docs/selenium)
- [TestNG vs Playwright Comparison](https://playwright.dev/docs/test-runners)

---

## 📞 Support & Contact

- **Issues:** [GitHub Issues](https://github.com/Aneeshsingh0786/selenium-to-playwright-converter/issues)
- **Discussions:** [GitHub Discussions](https://github.com/Aneeshsingh0786/selenium-to-playwright-converter/discussions)
- **Email:** aneesingh0786@gmail.com

---

## 📊 Project Stats

![Lines of Code](https://img.shields.io/badge/Lines%20of%20Code-4500+-blue)
![Files](https://img.shields.io/badge/Files-21-green)
![Test Coverage](https://img.shields.io/badge/Tests-Passing-brightgreen)
![Documentation](https://img.shields.io/badge/Documentation-Complete-orange)

---

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

[![Star History Chart](https://api.star-history.com/svg?repos=Aneeshsingh0786/selenium-to-playwright-converter&type=Date)](https://star-history.com/#Aneeshsingh0786/selenium-to-playwright-converter&Date)

---

<div align="center">

**Built with ❤️ using the B.L.A.S.T. Protocol**

[Report Bug](https://github.com/Aneeshsingh0786/selenium-to-playwright-converter/issues) · [Request Feature](https://github.com/Aneeshsingh0786/selenium-to-playwright-converter/issues) · [Documentation](https://github.com/Aneeshsingh0786/selenium-to-playwright-converter/wiki)

</div>
