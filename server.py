#!/usr/bin/env python3
"""
Flask API Server for Selenium → Playwright Converter
Integrates UI with conversion tools
"""

import os
import sys
from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
import tempfile
import shutil

# Add tools directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'tools'))

# Import conversion tools
from java_parser import parse_java_file
from converter import convert_to_playwright
from generator import generate_playwright_code
from file_manager import PlaywrightProjectManager
from validator import validate_playwright_code

app = Flask(__name__, static_folder='ui', static_url_path='')
CORS(app)

# Global config
OUTPUT_DIR = os.path.join(tempfile.gettempdir(), 'playwright_conversions')
os.makedirs(OUTPUT_DIR, exist_ok=True)


@app.route('/')
def index():
    """Serve the main UI"""
    return send_from_directory('ui', 'index.html')


@app.route('/api/convert', methods=['POST'])
def convert():
    """
    Convert Selenium Java code to Playwright

    Request body:
    {
        "javaCode": "string",
        "language": "javascript" | "typescript"
    }

    Response:
    {
        "status": "success" | "error",
        "playwrightCode": "string",
        "statistics": {...},
        "warnings": [...],
        "errors": [...]
    }
    """
    try:
        data = request.get_json()

        if not data or 'javaCode' not in data:
            return jsonify({
                'status': 'error',
                'error': 'Missing javaCode in request'
            }), 400

        java_code = data['javaCode']
        language = data.get('language', 'javascript')

        # Step 1: Parse Java code
        parsed_data = parse_java_file(java_code)

        if parsed_data['status'] != 'success':
            return jsonify({
                'status': 'error',
                'error': 'Failed to parse Java code',
                'errors': parsed_data.get('errors', []),
                'warnings': parsed_data.get('warnings', [])
            }), 400

        # Step 2: Convert to Playwright structure
        converted_data = convert_to_playwright(parsed_data, language)

        if converted_data['status'] != 'success':
            return jsonify({
                'status': 'error',
                'error': 'Conversion failed',
                'errors': converted_data.get('errors', []),
                'warnings': converted_data.get('warnings', [])
            }), 400

        # Step 3: Generate Playwright code
        playwright_code = generate_playwright_code(converted_data)

        # Step 4: Validate generated code
        validation_report = validate_playwright_code(playwright_code, converted_data)

        # Combine warnings from converter and validator
        all_warnings = (converted_data.get('warnings', []) +
                       validation_report.get('warnings', []))

        # Return response
        return jsonify({
            'status': 'success',
            'playwrightCode': playwright_code,
            'language': language,
            'testDescribe': converted_data['testDescribe'],
            'statistics': converted_data.get('statistics', {}),
            'warnings': all_warnings,
            'errors': validation_report.get('errors', []),
            'validationStatus': validation_report.get('status')
        })

    except Exception as e:
        print(f"Error in /api/convert: {str(e)}")
        import traceback
        traceback.print_exc()

        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@app.route('/api/download', methods=['POST'])
def download():
    """
    Generate and download a complete Playwright project as zip

    Request body: Same as conversion response

    Response: ZIP file
    """
    try:
        data = request.get_json()

        if not data or 'playwrightCode' not in data:
            return jsonify({
                'status': 'error',
                'error': 'Missing conversion data'
            }), 400

        playwright_code = data['playwrightCode']
        converted_data = {
            'status': 'success',
            'language': data.get('language', 'javascript'),
            'testDescribe': data.get('testDescribe', {'name': 'ConvertedTest'}),
            'statistics': data.get('statistics', {}),
            'warnings': data.get('warnings', []),
            'errors': data.get('errors', [])
        }

        # Create project
        manager = PlaywrightProjectManager(OUTPUT_DIR)
        result = manager.create_project(
            playwright_code,
            converted_data,
            f"playwright_project"
        )

        if result['status'] != 'success':
            return jsonify({
                'status': 'error',
                'error': 'Failed to create project'
            }), 500

        # Create zip
        zip_path = manager.create_zip()

        # Send zip file
        return send_file(
            zip_path,
            mimetype='application/zip',
            as_attachment=True,
            download_name='playwright_project.zip'
        )

    except Exception as e:
        print(f"Error in /api/download: {str(e)}")
        import traceback
        traceback.print_exc()

        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'service': 'Selenium to Playwright Converter',
        'version': '1.0.0'
    })


# Cleanup old conversion files on startup
def cleanup_old_files():
    """Clean up old conversion files"""
    try:
        if os.path.exists(OUTPUT_DIR):
            for item in os.listdir(OUTPUT_DIR):
                item_path = os.path.join(OUTPUT_DIR, item)
                try:
                    if os.path.isfile(item_path) or os.path.islink(item_path):
                        os.unlink(item_path)
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path)
                except Exception as e:
                    print(f"Failed to delete {item_path}: {e}")
    except Exception as e:
        print(f"Cleanup failed: {e}")


if __name__ == '__main__':
    print("=" * 60)
    print("Selenium → Playwright Converter Server")
    print("=" * 60)
    print("\n🚀 Starting Flask server...")
    print(f"   Output directory: {OUTPUT_DIR}")

    # Cleanup old files
    cleanup_old_files()
    print("   ✅ Cleaned up old conversion files")

    print("\n📡 Server running at:")
    print("   http://localhost:5000")
    print("\n💡 Open http://localhost:5000 in your browser")
    print("\n⌨️  Press Ctrl+C to stop the server\n")

    # Run server
    app.run(debug=True, host='0.0.0.0', port=5000)
