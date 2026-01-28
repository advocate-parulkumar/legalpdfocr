#!/usr/bin/env python3
"""
Batch PDF to TXT converter with folder structure preservation.
Processes all PDFs in Data folder (including subdirectories) and 
maintains the same folder structure in the output directory.
"""
import os
from pathlib import Path
from PyPDF2 import PdfReader

def pdf_to_txt(pdf_path, input_base, output_base):
    """Convert PDF to TXT file while preserving folder structure."""
    try:
        reader = PdfReader(pdf_path)
        num_pages = len(reader.pages)
        
        # Calculate relative path from input base
        pdf_path_obj = Path(pdf_path)
        rel_path = pdf_path_obj.relative_to(input_base)
        
        # Create corresponding output path
        output_rel_dir = rel_path.parent
        output_dir = Path(output_base) / output_rel_dir
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Create output filename
        output_file = output_dir / f"{pdf_path_obj.stem}.txt"
        
        print(f"Processing: {rel_path}")
        print(f"  Pages: {num_pages}", end=" | ")
        
        with open(output_file, "w", encoding='utf-8') as f:
            for i, page in enumerate(reader.pages):
                text = page.extract_text()
                f.write(f"--- Page {i+1} ---\n")
                f.write(text)
                f.write("\n\n")
        
        print(f"✓ Saved to: {output_file.relative_to(output_base)}")
        return True, str(rel_path)
        
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False, str(rel_path)

def batch_process(input_dir="Data", output_dir="output"):
    """Process all PDFs in input directory, preserving folder structure."""
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    
    # Create output base directory
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Find all PDF files recursively
    pdf_files = list(input_path.rglob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in {input_dir}/")
        return
    
    # Get folder statistics
    folders = set()
    for pdf in pdf_files:
        rel_folder = pdf.relative_to(input_path).parent
        if str(rel_folder) != '.':
            folders.add(str(rel_folder))
    
    print("="*70)
    print(f"📁 Found {len(pdf_files)} PDF file(s) in {len(folders)} folder(s)")
    print(f"📂 Input:  {input_dir}/")
    print(f"📂 Output: {output_dir}/")
    print("="*70)
    print()
    
    success_files = []
    fail_files = []
    
    for pdf_file in sorted(pdf_files):
        success, rel_path = pdf_to_txt(str(pdf_file), input_path, output_path)
        if success:
            success_files.append(rel_path)
        else:
            fail_files.append(rel_path)
    
    print()
    print("="*70)
    print("🎉 Batch processing complete!")
    print(f"  ✓ Successful: {len(success_files)}")
    print(f"  ✗ Failed: {len(fail_files)}")
    print(f"  📁 Folders created in output: {len(folders)}")
    print("="*70)
    
    if fail_files:
        print("\n⚠️  Failed files:")
        for f in fail_files:
            print(f"  - {f}")

if __name__ == "__main__":
    batch_process()
