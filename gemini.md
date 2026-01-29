# Project Constitution (gemini.md)

**Project Name:** TBD
**Last Updated:** 2026-01-30
**Status:** Initialization

---

## 🎯 North Star
**Selenium Java to Playwright JavaScript/TypeScript Converter**

Build a converter that transforms TestNG Selenium Java test code into equivalent Playwright JavaScript/TypeScript tests through a UI interface.

---

## 📊 Data Schemas

### Input Schema
```json
{
  "seleniumCode": "string - Java code containing Selenium WebDriver test logic with TestNG annotations",
  "outputLanguage": "enum ['javascript', 'typescript'] - Target Playwright language",
  "metadata": {
    "fileName": "string - Original file name (optional)",
    "testFramework": "TestNG"
  }
}
```

**Example Input:**
```java
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.testng.annotations.Test;

public class LoginTest {
    @Test
    public void testLogin() {
        WebDriver driver = new ChromeDriver();
        driver.get("https://example.com");
        driver.findElement(By.id("username")).sendKeys("user");
        driver.quit();
    }
}
```

### Output Schema (Payload)
```json
{
  "playwrightCode": "string - Converted Playwright test code",
  "language": "enum ['javascript', 'typescript']",
  "outputDirectory": "string - Path to generated files",
  "conversionReport": {
    "status": "enum ['success', 'partial', 'failed']",
    "warnings": ["array of string - Non-critical conversion notes"],
    "errors": ["array of string - Critical issues or unsupported features"],
    "statistics": {
      "totalLines": "number",
      "convertedMethods": "number",
      "skippedElements": "number"
    }
  }
}
```

**Example Output (TypeScript):**
```typescript
import { test, expect } from '@playwright/test';

test.describe('LoginTest', () => {
  test('testLogin', async ({ page }) => {
    await page.goto('https://example.com');
    await page.locator('#username').fill('user');
  });
});
```

---

## 🔗 Integrations

### External Services
- **UI Framework:** Web-based interface for code input/output
- **File System:** Local directory creation for converted files
- **Parser:** Java AST parser (e.g., JavaParser, Babel, or custom regex-based)
- **Code Generator:** Playwright test structure generator

### API Credentials Status
- No external API credentials required
- All processing done locally

---

## ⚖️ Behavioral Rules

### Conversion Principles
1. **Convert Everything:** Do not skip any test logic - attempt to convert all Selenium patterns
2. **Readability First:** Prioritize clean, readable Playwright code over strict 1:1 mapping
3. **Modern Patterns:** Use async/await and modern Playwright best practices
4. **Preserve Intent:** Maintain test purpose and assertions, even if syntax changes significantly

### TestNG → Playwright Mapping Rules
- `@Test` → `test()` function
- `@BeforeMethod` → `test.beforeEach()`
- `@AfterMethod` → `test.afterEach()`
- `@BeforeClass` → `test.beforeAll()`
- `@AfterClass` → `test.afterAll()`
- Class names become `test.describe()` blocks

### Selenium → Playwright Mapping Rules
- `driver.get(url)` → `await page.goto(url)`
- `driver.findElement(By.id())` → `page.locator('#id')`
- `driver.findElement(By.xpath())` → `page.locator('xpath=...')`
- `element.click()` → `await element.click()`
- `element.sendKeys()` → `await element.fill()`
- `driver.quit()` → handled by Playwright fixtures automatically

### Output Standards
- **TypeScript:** Include proper type annotations, use strict mode
- **JavaScript:** Clean ES6+ syntax, use async/await consistently
- **Formatting:** 2-space indentation, consistent quote style
- **Comments:** Preserve original comments, add conversion notes where helpful

### Constraints
- **Do Not:** Modify test logic or add assertions that weren't in the original
- **Do Not:** Skip or ignore any test methods
- **Do Warn:** When Selenium features have no direct Playwright equivalent
- **Do Suggest:** Better Playwright patterns in comments when applicable

---

## 🏗️ Architectural Invariants

### Core Principles
1. **Data-First:** All schemas must be defined before coding
2. **Self-Healing:** Tools must handle errors gracefully
3. **Deterministic:** Business logic must be predictable

### File Structure
```
├── gemini.md          # This file - Project Constitution
├── task_plan.md       # Phases and checklists
├── findings.md        # Research and discoveries
├── progress.md        # Activity log
├── .env               # API keys (to be created)
├── architecture/      # Layer 1: SOPs (to be created)
├── tools/             # Layer 3: Python scripts (to be created)
└── .tmp/              # Temporary files (to be created)
```

---

## 🛠️ Maintenance Log

### Known Issues
*Track recurring problems and their solutions*

None yet.

### Important Learnings
*Document critical discoveries that affect architecture*

None yet.

---

## 📝 Change History

### 2026-01-30 - Initial Creation
- Project constitution initialized
- Awaiting Discovery Questions to populate schemas and rules

---

**⚠️ REMEMBER:** This file is *law*. Update it when:
- A schema changes
- A rule is added
- Architecture is modified
