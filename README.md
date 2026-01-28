# PDF to Text Converter Tool

A Python-based tool for converting PDF files to text format with folder structure preservation. Perfect for batch processing legal documents while maintaining privacy through 100% local execution.

> [!IMPORTANT]
> **Disclaimer**: This tool is provided for educational purposes only. Misuse is strictly prohibited.

## 🔒 Privacy & Security

- **100% Local Processing** - All PDFs are processed on your system
- **No Internet Required** - Complete offline execution after initial setup
- **Data Privacy** - Your documents never leave your machine

## 📋 Features

- ✅ Batch process multiple PDFs at once
- ✅ Preserve folder structure from input to output
- ✅ Extract selectable text from PDFs (no OCR required for digital PDFs)
- ✅ Detailed progress reporting
- ✅ Support for nested folder hierarchies

## 📁 Directory Structure

```
ocr/
├── Data/                    # Place your PDF files here (with subfolders)
│   ├── folder1/
│   │   └── document.pdf
│   └── ...
├── output/                  # Converted TXT files (mirrors Data structure)
│   ├── folder1/
│   │   └── document.txt
│   └── ...
├── batch_pdf_to_txt.py     # Main batch processing script
├── pdf_to_txt.py           # Single file converter
├── ocr_script.py           # OCR-based converter (requires tesseract)
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher
- Linux / macOS / Windows

### Step 1: Clone the Repository (or Download)

```bash
git clone <repository-url>
cd ocr
```

### Step 2: Set Up Environment

It is recommended to use a virtual environment.

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Linux/macOS
# or
# venv\Scripts\activate   # Windows
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Add Your PDF Files

Place your PDF files in the `Data/` folder. You can organize them in subfolders.

```bash
# Example structure
Data/
├── category1/
│   ├── document1.pdf
│   └── document2.pdf
└── category2/
    └── document3.pdf
```

### Step 5: Run Batch Conversion

```bash
python batch_pdf_to_txt.py
```

The script will:
1. Scan all PDFs in the `Data/` folder (including subfolders)
2. Create matching folder structure in `output/`
3. Convert each PDF to a TXT file
4. Display progress and final summary

### Step 6: Access Your Results

Find your converted text files in the `output/` folder, organized in the same structure as your `Data/` folder.

## 📖 Usage Examples

### Batch Processing (Recommended)

Convert all PDFs in `Data/` folder with folder structure preservation:

```bash
python batch_pdf_to_txt.py
```

### Single File Conversion

Convert a single PDF file:

```bash
python pdf_to_txt.py /path/to/your/file.pdf
```

### OCR for Scanned PDFs

If you have scanned PDFs (images without selectable text), use the OCR script:

**Note:** Requires `tesseract-ocr` and `poppler-utils` system packages.

**Linux (Debian/Ubuntu):**
```bash
sudo apt-get update
sudo apt-get install -y tesseract-ocr poppler-utils
```

**Run OCR script:**
```bash
python ocr_script.py /path/to/scanned.pdf
```

## 🎯 Performance

- **Speed:** ~1-2 seconds per page (varies by PDF size)
- **Accuracy:** 100% for digital PDFs with selectable text
- **Storage:** Text files are typically 10-20% the size of PDFs

## 📄 License

Copyright 2026 LLM Advocates

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
# legalpdfocr
# legalpdfocr
# legalpdfocr
# legalpdfocr
# legalpdfocr
# legalpdfocr
# legalpdfocr
