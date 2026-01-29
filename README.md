# 🚀 Selenium Java → Playwright JavaScript/TypeScript Converter

A complete web-based converter that transforms **TestNG Selenium Java** tests into modern **Playwright JavaScript/TypeScript** tests. Built following the **B.L.A.S.T. Protocol** for deterministic, self-healing automation.

## ✨ Features

- ✅ **Complete Conversion**: TestNG annotations, Selenium API calls, locators, waits
- 🎨 **Modern UI**: Clean web interface with syntax highlighting
- 📦 **Full Project Generation**: Creates ready-to-run Playwright projects
- 🔍 **Validation**: Automatic code validation with warnings and suggestions
- 📊 **Detailed Reports**: Conversion statistics and quality metrics
- 💾 **One-Click Download**: Get complete project as ZIP file
- 🎯 **Smart Conversion**: Removes explicit waits, converts locators, adds async/await

## 🏗️ Architecture

Built with the **A.N.T. 3-Layer Architecture**:

### Layer 1: Architecture (`architecture/`)
- `conversion_logic.md` - Complete conversion rules and SOPs

### Layer 2: Navigation (Server)
- `server.py` - Flask API coordinating conversion flow

### Layer 3: Tools (`tools/`)
- `java_parser.py` - Java code parser
- `converter.py` - Selenium → Playwright converter
- `generator.py` - Code generator
- `file_manager.py` - Project structure creator
- `validator.py` - Code validator

### UI Layer (`ui/`)
- `index.html` - Web interface
- `style.css` - Professional styling
- `app.js` - Client-side logic

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Web browser (Chrome, Firefox, Safari, Edge)

### Installation & Running

1. **Clone/Navigate to the project:**
   ```bash
   cd selenium-to-playwrite\ converted
   ```

2. **Start the server:**
   ```bash
   ./start_server.sh
   ```

   Or manually:
   ```bash
   # Create virtual environment
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Install dependencies
   pip install flask flask-cors

   # Run server
   python server.py
   ```

3. **Open in browser:**
   ```
   http://localhost:5000
   ```

4. **Convert your code:**
   - Paste Selenium Java code in left panel
   - Select JavaScript or TypeScript
   - Click "Convert to Playwright"
   - Download complete project as ZIP

## 📖 Usage Example

### Input (Selenium Java TestNG):
```java
import org.openqa.selenium.By;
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

### Output (Playwright JavaScript):
```javascript
import { test, expect } from '@playwright/test';

test.describe('LoginTest', () => {
  test('testLogin', async ({ page }) => {
    await page.goto('https://example.com');
    await page.locator('#username').fill('user');
  });
});
```

## 🎯 Conversion Mapping

### TestNG → Playwright Test
- `@Test` → `test('name', async ({ page }) => {})`
- `@BeforeMethod` → `test.beforeEach()`
- `@AfterMethod` → `test.afterEach()`
- `@BeforeClass` → `test.beforeAll()`
- `@AfterClass` → `test.afterAll()`

### Selenium API → Playwright API
- `driver.get(url)` → `await page.goto(url)`
- `driver.findElement(By.id('x'))` → `page.locator('#x')`
- `driver.findElement(By.xpath('x'))` → `page.locator('xpath=x')`
- `element.click()` → `await element.click()`
- `element.sendKeys(text)` → `await element.fill(text)`
- `element.getText()` → `await element.textContent()`
- `driver.quit()` → Auto-handled by Playwright fixtures

## 📂 Project Structure

```
selenium-to-playwrite converted/
├── architecture/           # Layer 1: SOPs and conversion rules
│   └── conversion_logic.md
├── tools/                  # Layer 3: Conversion tools
│   ├── java_parser.py
│   ├── converter.py
│   ├── generator.py
│   ├── file_manager.py
│   ├── validator.py
│   └── pipeline_test.py
├── ui/                     # Web interface
│   ├── index.html
│   ├── style.css
│   └── app.js
├── server.py               # Flask API server
├── start_server.sh         # Quick start script
├── requirements.txt        # Python dependencies
├── gemini.md              # Project constitution
├── task_plan.md           # Implementation roadmap
├── findings.md            # Research discoveries
└── progress.md            # Development log
```

## 🧪 Testing

### Test Individual Tools
```bash
cd tools

# Test parser
python3 java_parser.py

# Test converter
python3 converter.py

# Test generator
python3 generator.py

# Test file manager
python3 file_manager.py

# Test validator
python3 validator.py

# Test complete pipeline
python3 pipeline_test.py
```

### API Endpoints

- `GET /` - Web UI
- `POST /api/convert` - Convert code
- `POST /api/download` - Download project ZIP
- `GET /api/health` - Health check

## 📊 Conversion Statistics

The converter tracks:
- Total methods found
- Methods successfully converted
- Selenium API calls converted
- Elements skipped (with warnings)

## ⚠️ Known Limitations

1. **Data Providers**: `@DataProvider` methods require manual conversion
2. **Complex Waits**: Some WebDriverWait patterns may need manual review
3. **Chained Calls**: Some chained method calls may not convert perfectly
4. **Custom Utilities**: Custom helper methods need manual adaptation

## 🤝 Contributing

This project follows the **B.L.A.S.T. Protocol**:
- **B**lueprint: Define requirements in `gemini.md`
- **L**ink: Test connectivity and integrations
- **A**rchitect: Build deterministic tools
- **S**tylize: Polish UI and UX
- **T**rigger: Deploy and automate

When making changes:
1. Update the SOP in `architecture/` FIRST
2. Update the tool implementation
3. Run tests to verify
4. Update documentation

## 📝 License

MIT License - See project files for details

## 🙏 Credits

- Built with the B.L.A.S.T. Protocol
- Powered by [Playwright](https://playwright.dev)
- Syntax highlighting by [CodeMirror](https://codemirror.net)

## 🔗 Resources

- [Playwright Documentation](https://playwright.dev/docs/intro)
- [Playwright Best Practices](https://playwright.dev/docs/best-practices)
- [TestNG Documentation](https://testng.org)
- [Selenium Documentation](https://selenium.dev)

## 📞 Support

For issues, questions, or contributions:
1. Check the documentation
2. Review `findings.md` for known issues
3. Check `progress.md` for implementation status
4. Review `task_plan.md` for roadmap

---

**Built with ❤️ using the B.L.A.S.T. Protocol**
