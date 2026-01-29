# Findings

## Research & Discoveries

**Last Updated:** 2026-01-30

---

## Technical Discoveries

### Market Gap Identified
**CRITICAL FINDING:** No existing Selenium Java → Playwright JavaScript/TypeScript converter was found in the market. Available tools focus on:
- Same-language conversions (Selenium JS → Playwright JS)
- Compatibility layers (Selenium Java → Playwright Java via Playwrightium)
- Manual migration guides only

**Opportunity:** We're building a tool that fills a genuine market need!

### Java Parser Options
**JavaParser** (github.com/javaparser/javaparser) is the industry-standard choice:
- Supports Java 1.0 through Java 25
- Provides complete Abstract Syntax Tree (AST) representation
- Includes JavaSymbolSolver for analyzing relationships between elements and declarations
- Can serialize AST to JSON (version 3.6.17+)
- Actively maintained and well-documented

**Alternative:** Eclipse JDT - More complex, IDE-focused, but very powerful for refactoring tasks.

### Migration Patterns Discovered
From Playwright and TestNG integration research:
- **Async/await conversion:** All Playwright operations are async - need to wrap in async functions
- **Auto-waiting:** Playwright auto-waits, so explicit waits (`Thread.sleep()`, `WebDriverWait`) should be removed
- **Browser context pattern:** Each test gets its own `BrowserContext` and `Page` (cleaner than Selenium's driver management)
- **Locator API:** Playwright uses modern `page.locator()` instead of `findElement()`

### TestNG → Playwright Test Mapping
- `@BeforeClass` → `test.beforeAll()`
- `@AfterClass` → `test.afterAll()`
- `@BeforeMethod` → `test.beforeEach()`
- `@AfterMethod` → `test.afterEach()`
- `@Test` → `test('name', async ({ page }) => {})`
- Test classes → `test.describe()` blocks

---

## Constraints & Limitations

### Technical Constraints
1. **Cross-language complexity:** Java (object-oriented) to JavaScript/TypeScript (multi-paradigm) requires semantic understanding, not just syntax mapping
2. **Type system differences:** Java's static typing → TypeScript types (good) or loose JS (need validation)
3. **Async transformation:** Java blocking calls → JavaScript async/await (major paradigm shift)
4. **No 1:1 mapping:** Some Selenium patterns don't have direct Playwright equivalents

### Parser Limitations
- JavaParser works in Node.js via `java-ast` npm package, but native Java implementation is more robust
- May need to run JavaParser as a subprocess or use the npm wrapper

---

## Resources

### Code Conversion Tools
- [Selenium to Playwright Converter (JS only)](https://ray.run/tools/selenium-to-playwright) - Reference for conversion patterns
- [JavaParser GitHub](https://github.com/javaparser/javaparser) - Java AST parser
- [java-ast NPM package](https://www.npmjs.com/package/java-ast) - Node.js wrapper for JavaParser

### Migration Guides
- [Migrating from Selenium to Playwright](https://www.browserless.io/blog/migrating-selenium-to-playwright) - Best practices
- [Playwright vs Selenium Guide](https://www.browserstack.com/guide/playwright-vs-selenium) - Feature comparison
- [Allegro Tech: Selenium to Playwright in Java](https://blog.allegro.tech/2024/08/selenium-playwright-migration.html) - Real-world migration case study

### Playwright Documentation
- [Playwright Best Practices](https://playwright.dev/docs/best-practices)
- [Playwright Test Runners](https://playwright.dev/java/docs/test-runners)
- [Migrating from Testing Library](https://playwright.dev/docs/testing-library)

### Java AST Resources
- [Getting Started with JavaParser Tutorial](https://tomassetti.me/getting-started-with-javaparser-analyzing-java-code-programmatically/)
- [Eclipse JDT AST Guide](https://vogella.com/tutorials/EclipseJDT/article.html)
- [Convert Java Code to AST Guide](https://www.javathinking.com/blog/convert-java-code-to-ast/)

---

## Dependencies Identified

### Backend/Parser Layer
- **JavaParser** (or java-ast npm) - Java code parsing
- **Node.js/Python** - Conversion engine runtime
- JSON handling for AST manipulation

### Conversion Engine
- Template engine for code generation (e.g., Handlebars, EJS, or string builders)
- Mapping library for Selenium → Playwright API translation
- Regex utilities for pattern matching

### Frontend/UI Layer
- Web framework (React, Vue, or vanilla HTML/JS)
- Code editor component (Monaco Editor, CodeMirror)
- Syntax highlighting for Java and JavaScript/TypeScript
- File download/zip generation library

### Output Generation
- File system utilities
- Directory structure creation
- Package.json generation for Playwright projects

---

## Notes
- This file captures all research findings and discoveries
- Add entries chronologically with dates
- Reference specific tools or architecture files when relevant
