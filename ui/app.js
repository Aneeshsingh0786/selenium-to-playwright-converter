// Selenium → Playwright Converter - Client-side JavaScript

// Global state
let conversionData = null;
let inputEditor = null;
let outputEditor = null;

// Sample Java code
const SAMPLE_CODE = `import org.openqa.selenium.By;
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
}`;

// Initialize CodeMirror editors
function initializeEditors() {
    // Input editor (Java)
    inputEditor = CodeMirror.fromTextArea(document.getElementById('inputCode'), {
        mode: 'text/x-java',
        theme: 'monokai',
        lineNumbers: true,
        autoCloseBrackets: true,
        matchBrackets: true,
        indentUnit: 4,
        tabSize: 4,
        lineWrapping: true
    });

    // Output editor (JavaScript/TypeScript)
    outputEditor = CodeMirror.fromTextArea(document.getElementById('outputCode'), {
        mode: 'javascript',
        theme: 'monokai',
        lineNumbers: true,
        readOnly: true,
        lineWrapping: true
    });
}

// Load sample code
function loadSample() {
    inputEditor.setValue(SAMPLE_CODE);
    showStatus('Sample code loaded', 'success');
}

// Clear input
function clearInput() {
    inputEditor.setValue('');
    outputEditor.setValue('');
    hideReport();
    document.getElementById('downloadBtn').disabled = true;
    clearStatus();
}

// Convert code
async function convertCode() {
    const javaCode = inputEditor.getValue().trim();

    if (!javaCode) {
        showStatus('Please enter some Java code to convert', 'error');
        return;
    }

    const language = document.getElementById('language').value;

    // Show loading
    showLoading();
    clearStatus();

    try {
        // Call backend API
        const response = await fetch('/api/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                javaCode: javaCode,
                language: language
            })
        });

        const data = await response.json();

        hideLoading();

        if (data.status === 'success') {
            // Display converted code
            outputEditor.setValue(data.playwrightCode);

            // Update editor mode based on language
            const mode = language === 'typescript' ? 'text/typescript' : 'javascript';
            outputEditor.setOption('mode', mode);

            // Store conversion data
            conversionData = data;

            // Show report
            showReport(data);

            // Enable download button
            document.getElementById('downloadBtn').disabled = false;

            // Show success message
            const stats = data.statistics;
            showStatus(
                `✅ Converted successfully! ${stats.convertedMethods} methods, ${stats.seleniumCallsConverted} Selenium calls`,
                'success'
            );
        } else {
            showStatus('❌ Conversion failed: ' + (data.error || 'Unknown error'), 'error');
            outputEditor.setValue('// Conversion failed. Please check your input code.');
        }
    } catch (error) {
        hideLoading();
        showStatus('❌ Error connecting to server: ' + error.message, 'error');
        console.error('Conversion error:', error);
    }
}

// Copy output to clipboard
async function copyOutput() {
    const code = outputEditor.getValue();

    if (!code || code.startsWith('//')) {
        showStatus('Nothing to copy', 'warning');
        return;
    }

    try {
        await navigator.clipboard.writeText(code);
        showStatus('✅ Copied to clipboard!', 'success');

        // Change button text temporarily
        const btn = document.getElementById('copyBtn');
        const originalText = btn.textContent;
        btn.textContent = 'Copied!';
        setTimeout(() => {
            btn.textContent = originalText;
        }, 2000);
    } catch (error) {
        showStatus('❌ Failed to copy to clipboard', 'error');
    }
}

// Download project as zip
async function downloadProject() {
    if (!conversionData) {
        showStatus('No conversion data available', 'error');
        return;
    }

    showLoading();

    try {
        const response = await fetch('/api/download', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(conversionData)
        });

        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `playwright_project_${Date.now()}.zip`;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);

            hideLoading();
            showStatus('✅ Project downloaded successfully!', 'success');
        } else {
            hideLoading();
            showStatus('❌ Failed to download project', 'error');
        }
    } catch (error) {
        hideLoading();
        showStatus('❌ Download error: ' + error.message, 'error');
    }
}

// Show conversion report
function showReport(data) {
    const reportSection = document.getElementById('reportSection');
    const reportContent = document.getElementById('reportContent');

    const stats = data.statistics;
    const warnings = data.warnings || [];

    let html = `
        <div class="report-stat">
            <div class="report-stat-label">Total Methods</div>
            <div class="report-stat-value">${stats.totalMethods}</div>
        </div>
        <div class="report-stat">
            <div class="report-stat-label">Converted Methods</div>
            <div class="report-stat-value">${stats.convertedMethods}</div>
        </div>
        <div class="report-stat">
            <div class="report-stat-label">Selenium Calls</div>
            <div class="report-stat-value">${stats.seleniumCallsConverted}</div>
        </div>
        <div class="report-stat">
            <div class="report-stat-label">Skipped Elements</div>
            <div class="report-stat-value">${stats.skippedElements}</div>
        </div>
    `;

    if (warnings.length > 0) {
        html += `
            <div class="report-warnings">
                <h4>⚠️ Warnings (${warnings.length})</h4>
                <ul>
                    ${warnings.map(w => `<li>${w}</li>`).join('')}
                </ul>
            </div>
        `;
    }

    reportContent.innerHTML = html;
    reportSection.style.display = 'block';
}

// Hide report
function hideReport() {
    document.getElementById('reportSection').style.display = 'none';
}

// Show status message
function showStatus(message, type) {
    const statusEl = document.getElementById('statusMessage');
    statusEl.textContent = message;
    statusEl.className = `status-message ${type}`;
}

// Clear status message
function clearStatus() {
    const statusEl = document.getElementById('statusMessage');
    statusEl.className = 'status-message';
    statusEl.textContent = '';
}

// Show loading overlay
function showLoading() {
    document.getElementById('loadingOverlay').classList.add('active');
}

// Hide loading overlay
function hideLoading() {
    document.getElementById('loadingOverlay').classList.remove('active');
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    initializeEditors();

    // Auto-load sample on first visit
    if (!localStorage.getItem('visited')) {
        loadSample();
        localStorage.setItem('visited', 'true');
    }

    // Add keyboard shortcuts
    document.addEventListener('keydown', (e) => {
        // Ctrl/Cmd + Enter to convert
        if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
            e.preventDefault();
            convertCode();
        }
    });
});
