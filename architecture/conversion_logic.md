# Conversion Logic SOP

**Purpose:** Define the deterministic rules for converting Selenium Java TestNG tests to Playwright JavaScript/TypeScript.

**Last Updated:** 2026-01-30

---

## Overview

This SOP defines the exact conversion logic that `tools/converter.py` must follow. Any changes to conversion behavior must update this document FIRST, then update the code.

---

## Input Requirements

### Valid Input
- Java source code containing Selenium WebDriver API calls
- TestNG annotations (@Test, @BeforeMethod, etc.)
- Standard Java syntax (Java 8+)

### Invalid Input (Should Error)
- Empty strings
- Non-Java code
- Malformed syntax (missing braces, etc.)

---

## Conversion Rules

### 1. TestNG Annotation Mapping

| Java (TestNG) | Playwright (JS/TS) | Notes |
|---------------|-------------------|-------|
| `@Test` | `test('methodName', async ({ page }) => {})` | Method name extracted from Java method |
| `@Test(description="...")` | `test('description', async ({ page }) => {})` | Use description if present |
| `@BeforeMethod` | `test.beforeEach(async ({ page }) => {})` | Runs before each test |
| `@AfterMethod` | `test.afterEach(async ({ page }) => {})` | Runs after each test |
| `@BeforeClass` | `test.beforeAll(async () => {})` | No page fixture (runs once) |
| `@AfterClass` | `test.afterAll(async () => {})` | No page fixture (runs once) |
| `@BeforeSuite` | `// NOTE: No direct equivalent - use beforeAll` | Add comment |
| `@AfterSuite` | `// NOTE: No direct equivalent - use afterAll` | Add comment |
| `@DataProvider` | `// TODO: Manual conversion needed for data-driven tests` | Cannot auto-convert |

### 2. Class Structure Mapping

**Java:**
```java
public class LoginTest {
    @Test
    public void testValidLogin() { ... }

    @Test
    public void testInvalidLogin() { ... }
}
```

**Playwright:**
```javascript
test.describe('LoginTest', () => {
  test('testValidLogin', async ({ page }) => { ... });

  test('testInvalidLogin', async ({ page }) => { ... });
});
```

**Rule:** Java class name becomes `test.describe()` block name.

### 3. WebDriver Initialization Removal

**Java patterns to REMOVE:**
```java
WebDriver driver = new ChromeDriver();
WebDriver driver = new FirefoxDriver();
driver = new EdgeDriver();
System.setProperty("webdriver.chrome.driver", ...);
```

**Replacement:** None (Playwright handles this via fixtures)

**Comment to add:** `// Browser initialization handled by Playwright fixtures`

### 4. Selenium API → Playwright API Mapping

#### Navigation
| Selenium | Playwright | Notes |
|----------|-----------|-------|
| `driver.get("url")` | `await page.goto('url')` | |
| `driver.navigate().to("url")` | `await page.goto('url')` | |
| `driver.navigate().back()` | `await page.goBack()` | |
| `driver.navigate().forward()` | `await page.goForward()` | |
| `driver.navigate().refresh()` | `await page.reload()` | |

#### Locators
| Selenium | Playwright | Notes |
|----------|-----------|-------|
| `driver.findElement(By.id("x"))` | `page.locator('#x')` | CSS selector |
| `driver.findElement(By.name("x"))` | `page.locator('[name="x"]')` | Attribute selector |
| `driver.findElement(By.className("x"))` | `page.locator('.x')` | CSS selector |
| `driver.findElement(By.tagName("x"))` | `page.locator('x')` | Tag selector |
| `driver.findElement(By.linkText("x"))` | `page.locator('text="x"')` | Exact text |
| `driver.findElement(By.partialLinkText("x"))` | `page.locator('text=/x/')` | Regex |
| `driver.findElement(By.cssSelector("x"))` | `page.locator('x')` | Direct use |
| `driver.findElement(By.xpath("x"))` | `page.locator('xpath=x')` | Prefix with 'xpath=' |
| `driver.findElements(By.x)` | `page.locator('x')` | Returns array automatically |

#### Element Interactions
| Selenium | Playwright | Notes |
|----------|-----------|-------|
| `element.click()` | `await element.click()` | Add await |
| `element.sendKeys("text")` | `await element.fill('text')` | fill() for inputs |
| `element.clear()` | `await element.clear()` | |
| `element.submit()` | `await element.press('Enter')` | Alternative approach |
| `element.getText()` | `await element.textContent()` | |
| `element.getAttribute("x")` | `await element.getAttribute('x')` | |
| `element.isDisplayed()` | `await element.isVisible()` | |
| `element.isEnabled()` | `await element.isEnabled()` | |
| `element.isSelected()` | `await element.isChecked()` | For checkboxes/radio |

#### Waits (Remove Explicit Waits)
| Selenium | Playwright | Notes |
|----------|-----------|-------|
| `new WebDriverWait(driver, 10)` | `// Auto-wait enabled` | Remove entirely |
| `wait.until(ExpectedConditions.visibilityOf(element))` | `await element.waitFor({ state: 'visible' })` | Optional - usually unnecessary |
| `Thread.sleep(1000)` | `// REMOVED: Use auto-wait instead` | Remove hard waits |
| `implicitlyWait(10)` | `// Auto-wait enabled` | Remove entirely |

#### Assertions (TestNG → Playwright)
| TestNG | Playwright | Notes |
|--------|-----------|-------|
| `Assert.assertEquals(a, b)` | `expect(a).toBe(b)` | Import expect from @playwright/test |
| `Assert.assertTrue(condition)` | `expect(condition).toBeTruthy()` | |
| `Assert.assertFalse(condition)` | `expect(condition).toBeFalsy()` | |
| `Assert.assertNull(value)` | `expect(value).toBeNull()` | |
| `Assert.assertNotNull(value)` | `expect(value).not.toBeNull()` | |

#### Browser Actions
| Selenium | Playwright | Notes |
|----------|-----------|-------|
| `driver.quit()` | `// Auto-handled by fixtures` | Remove |
| `driver.close()` | `// Auto-handled by fixtures` | Remove |
| `driver.getTitle()` | `await page.title()` | |
| `driver.getCurrentUrl()` | `page.url()` | Sync in Playwright |
| `driver.getPageSource()` | `await page.content()` | |

### 5. Async/Await Transformation

**Rule:** ALL Playwright API calls that interact with the browser must be prefixed with `await`.

**Exception:** `page.url()`, `page.locator()` (without action) are synchronous.

### 6. Import Statement Generation

**JavaScript:**
```javascript
import { test, expect } from '@playwright/test';
```

**TypeScript:**
```typescript
import { test, expect } from '@playwright/test';
```

---

## Edge Cases & Special Handling

### 1. Select Dropdowns
**Java (Selenium):**
```java
Select dropdown = new Select(driver.findElement(By.id("dropdown")));
dropdown.selectByVisibleText("Option 1");
```

**Playwright:**
```javascript
await page.locator('#dropdown').selectOption('Option 1');
// OR
await page.selectOption('#dropdown', 'Option 1');
```

### 2. Alerts
**Java:**
```java
Alert alert = driver.switchTo().alert();
alert.accept();
```

**Playwright:**
```javascript
page.on('dialog', dialog => dialog.accept());
// OR
await page.getByRole('button').click(); // trigger alert
```

### 3. Frames/iFrames
**Java:**
```java
driver.switchTo().frame("frameName");
```

**Playwright:**
```javascript
const frame = page.frame({ name: 'frameName' });
await frame.locator('...').click();
```

### 4. Windows/Tabs
**Java:**
```java
String mainWindow = driver.getWindowHandle();
driver.switchTo().window(mainWindow);
```

**Playwright:**
```javascript
const [newPage] = await Promise.all([
  context.waitForEvent('page'),
  page.click('a[target="_blank"]')
]);
await newPage.locator('...').click();
```

---

## Error Handling

### When conversion cannot be completed:
1. **Add comment:** `// TODO: Manual conversion needed - [reason]`
2. **Log warning:** Add to conversion report warnings array
3. **Continue conversion:** Don't halt on single unconvertible line

### When input is invalid:
1. **Return error:** Status = 'failed'
2. **Provide message:** Clear explanation of what's wrong
3. **Suggest fix:** If possible

---

## Output Formatting

### Indentation
- 2 spaces (JavaScript/TypeScript standard)
- Consistent throughout

### Quotes
- Single quotes for strings (JavaScript convention)
- Template literals for string interpolation

### Comments
- Preserve original Java comments where relevant
- Add conversion notes for non-obvious transformations
- Add TODO comments for manual work needed

---

## Self-Annealing Rules

If a conversion produces invalid Playwright code:
1. **Analyze:** Check which rule was misapplied
2. **Update this SOP:** Add the edge case
3. **Fix converter.py:** Implement the correction
4. **Test:** Verify the fix works
5. **Document in findings.md:** Record the learning
