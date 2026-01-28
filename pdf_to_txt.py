#!/usr/bin/env python3
"""
Simple PDF to TXT converter using PyPDF2.
Works for PDFs with selectable text (not scanned images).
"""
import sys
import os

from PyPDF2 import PdfReader

def pdf_to_txt(pdf_path):
    """Convert PDF to TXT file."""
    if not os.path.exists(pdf_path):
        print(f"Error: File {pdf_path} not found.")
        return
    
    print(f"Processing {pdf_path}...")
    
    try:
        reader = PdfReader(pdf_path)
        num_pages = len(reader.pages)
        print(f"Found {num_pages} page(s)")
        
        output_file = os.path.splitext(pdf_path)[0] + ".txt"
        
        with open(output_file, "w", encoding='utf-8') as f:
            for i, page in enumerate(reader.pages):
                print(f"Extracting text from page {i+1}/{num_pages}...")
                text = page.extract_text()
                f.write(f"--- Page {i+1} ---\n")
                f.write(text)
                f.write("\n\n")
        
        print(f"✓ Conversion complete!")
        print(f"  Output saved to: {output_file}")
        
    except Exception as e:
        print(f"Error processing PDF: {e}")
        return

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_txt.py <pdf_file>")
        print("\nNote: This script extracts selectable text from PDFs.")
        print("For scanned images, use ocr_script.py instead (requires tesseract).")
    else:
        pdf_to_txt(sys.argv[1])
