# Task Plan - Selenium Java to Playwright Converter

## Project Overview
**Project:** Selenium Java to Playwright JavaScript/TypeScript Converter
**Status:** Phase 0 - Initialization
**Last Updated:** 2026-01-30

---

## B.L.A.S.T. Phases

### ✅ Phase 0: Initialization
- [x] Create project memory files
- [x] Answer Discovery Questions
- [x] Define Data Schema in gemini.md
- [x] Research existing Selenium to Playwright conversion tools
- [x] Complete Blueprint
- [x] Get Blueprint approval from user

### ✅ Phase 1: Blueprint (Vision & Logic)
- [x] Discovery Questions answered
- [x] Data Schema defined (Input: Selenium Java code → Output: Playwright JS/TS code)
- [x] Research completed (AST parsers, conversion strategies)
- [x] Blueprint approved by user

### ✅ Phase 2: Link (Connectivity)
- [x] Create directory structure (architecture/, tools/, .tmp/)
- [x] Set up Python environment
- [x] Test file I/O operations
- [x] Create handshake test for Java parsing
- [x] Verify basic pattern extraction works

### ✅ Phase 3: Architect (3-Layer Build)
- [x] Architecture SOPs created (conversion logic, mapping rules)
- [x] Parser tool developed (java_parser.py)
- [x] Conversion engine developed (converter.py)
- [x] Code generator developed (generator.py)
- [x] File manager developed (file_manager.py)
- [x] Validator developed (validator.py)
- [x] End-to-end pipeline tested and working

### ✅ Phase 4: Stylize (Refinement & UI)
- [x] Code formatting for generated Playwright code
- [x] Web UI interface created
- [x] Conversion report generation
- [x] Professional styling and UX
- [x] Flask API server integration

### ✅ Phase 5: Trigger (Deployment)
- [x] Flask web server deployment ready
- [x] Quick start script created (start_server.sh)
- [x] Virtual environment setup automated
- [x] Complete documentation (README.md)
- [x] Project ready for production use
- [ ] Setup automation/CI integration (if needed)
- [ ] Documentation finalized

---

## Current Goals
1. Complete Phase 0 initialization ✅
2. Gather user requirements via Discovery Questions
3. Research existing conversion tools and strategies
4. Define conversion data schema

---

## 📐 BLUEPRINT - Technical Architecture

### System Architecture (3-Layer A.N.T. Model)

```
┌─────────────────────────────────────────────────────────────┐
│                        UI LAYER                              │
│  - Code input textarea (Java Selenium + TestNG)             │
│  - Output display (Playwright JS/TS)                        │
│  - Language selector (JS vs TS)                             │
│  - Download button (zip with files)                         │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   NAVIGATION LAYER                           │
│  (This is where the LLM/logic routing happens)              │
│  1. Receives Java code from UI                              │
│  2. Routes to Parser Tool                                   │
│  3. Routes parsed AST to Converter Tool                     │
│  4. Routes converted code to Generator Tool                 │
│  5. Returns formatted output to UI                          │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    TOOLS LAYER (Deterministic)               │
│                                                              │
│  ┌──────────────────┐  ┌──────────────────┐                │
│  │  java_parser.py  │  │ converter.py     │                │
│  │  - Parse Java    │→ │ - AST → PW Map   │                │
│  │  - Extract AST   │  │ - Apply rules    │                │
│  └──────────────────┘  └──────────────────┘                │
│           ↓                      ↓                           │
│  ┌──────────────────┐  ┌──────────────────┐                │
│  │  validator.py    │  │ generator.py     │                │
│  │  - Check syntax  │  │ - Code gen       │                │
│  │  - Warn issues   │  │ - Format output  │                │
│  └──────────────────┘  └──────────────────┘                │
│                                                              │
│  ┌──────────────────────────────────────────┐              │
│  │  file_manager.py                          │              │
│  │  - Create output directory                │              │
│  │  - Generate package.json                  │              │
│  │  - Create playwright.config.js/ts         │              │
│  │  - Zip files for download                 │              │
│  └──────────────────────────────────────────┘              │
└─────────────────────────────────────────────────────────────┘
```

### Conversion Pipeline (Data Flow)

```
Input Java Code (String)
    ↓
[1] Parse with JavaParser → AST (JSON)
    ↓
[2] Extract Test Metadata
    - Class names
    - Method names
    - Annotations (@Test, @BeforeMethod, etc.)
    - Import statements
    - Selenium API calls
    ↓
[3] Apply Conversion Rules (gemini.md)
    - Map TestNG → Playwright Test
    - Map Selenium API → Playwright API
    - Convert blocking → async/await
    - Transform locators (By.id → '#id')
    ↓
[4] Generate Playwright Code
    - Build import statements
    - Create test.describe() blocks
    - Generate test() functions
    - Add fixtures ({ page })
    - Format with proper indentation
    ↓
[5] Create Project Structure
    - /tests/converted-test.spec.js|ts
    - /package.json
    - /playwright.config.js|ts
    ↓
Output: Zip file + Display in UI
```

### Core Conversion Rules (Implemented in converter.py)

#### TestNG Annotation Mapping
```python
TESTNG_TO_PLAYWRIGHT = {
    "@Test": "test('methodName', async ({ page }) => { ... })",
    "@BeforeMethod": "test.beforeEach(async ({ page }) => { ... })",
    "@AfterMethod": "test.afterEach(async ({ page }) => { ... })",
    "@BeforeClass": "test.beforeAll(async () => { ... })",
    "@AfterClass": "test.afterAll(async () => { ... })",
    "@DataProvider": "// Manual conversion needed - see comment",
}
```

#### Selenium API Mapping
```python
SELENIUM_TO_PLAYWRIGHT = {
    "driver.get(url)": "await page.goto(url)",
    "driver.findElement(By.id('x'))": "page.locator('#x')",
    "driver.findElement(By.name('x'))": "page.locator('[name=\"x\"]')",
    "driver.findElement(By.className('x'))": "page.locator('.x')",
    "driver.findElement(By.xpath('x'))": "page.locator('xpath=x')",
    "driver.findElement(By.cssSelector('x'))": "page.locator('x')",
    "element.click()": "await element.click()",
    "element.sendKeys(text)": "await element.fill(text)",
    "element.getText()": "await element.textContent()",
    "element.isDisplayed()": "await element.isVisible()",
    "driver.quit()": "// Auto-handled by Playwright fixtures",
    "driver.close()": "// Auto-handled by Playwright fixtures",
    "new WebDriverWait(driver, 10)": "// Auto-wait - remove explicit wait",
}
```

### Phase-by-Phase Implementation Plan

#### Phase 2: Link (Connectivity) ✓
- Set up Node.js project
- Install dependencies (JavaParser wrapper, if using npm)
- Test file I/O operations
- Verify Java code parsing works

#### Phase 3: Architect (Build Tools)

**Tool 1: `tools/java_parser.py`**
- Input: Java code string
- Output: AST JSON
- Uses: JavaParser library or regex-based extraction
- Edge cases: Malformed Java, missing imports

**Tool 2: `tools/converter.py`**
- Input: AST JSON
- Output: Playwright code structure (intermediate JSON)
- Uses: Mapping rules from gemini.md
- Edge cases: Unsupported Selenium methods, complex waits

**Tool 3: `tools/generator.py`**
- Input: Playwright code structure
- Output: Formatted JS/TS code string
- Uses: Template engine or string builder
- Edge cases: TypeScript type generation, async/await placement

**Tool 4: `tools/file_manager.py`**
- Input: Generated code, project metadata
- Output: Directory structure, zip file
- Uses: File system libraries
- Edge cases: Special characters in filenames

**Tool 5: `tools/validator.py`**
- Input: Generated Playwright code
- Output: Warnings/errors array
- Uses: Basic syntax checks, pattern matching
- Edge cases: False positives for valid code

#### Phase 4: Stylize (UI & Polish)
- Build web interface (HTML + CSS + JS)
- Integrate code editor (Monaco Editor)
- Add syntax highlighting
- Style conversion report
- Add download functionality

#### Phase 5: Trigger (Deployment)
- Deploy as web app (Vercel, Netlify, or local server)
- OR package as desktop app (Electron)
- Create documentation
- Add example conversions

---

## Key Technical Decisions

### Decision 1: Parser Technology
**Options:**
- A) Use JavaParser (Java library) via subprocess
- B) Use java-ast (NPM wrapper)
- C) Regex-based extraction (lightweight)

**Recommendation:** Start with **Option C (Regex)** for MVP, upgrade to JavaParser if needed for complex cases.

### Decision 2: Runtime Environment
**Recommendation:** Node.js + Python hybrid
- Node.js for UI/server
- Python for conversion tools (easier AST manipulation)

### Decision 3: UI Framework
**Recommendation:** Vanilla HTML + Monaco Editor (lightweight, fast, no build complexity)

---

## Notes
- This is a code-to-code converter/transpiler project
- Requires AST parsing and code generation capabilities
- Must maintain test logic equivalence across frameworks
- **CRITICAL:** No coding in `tools/` until this Blueprint is approved!
