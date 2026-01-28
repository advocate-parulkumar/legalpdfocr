from PIL import Image, ImageDraw, ImageFont
import os
import subprocess
import sys

def create_test_pdf(filename="test.pdf"):
    img = Image.new('RGB', (200, 100), color = (255, 255, 255))
    d = ImageDraw.Draw(img)
    # Use default font
    d.text((10,10), "Hello World", fill=(0,0,0))
    img.save(filename, "PDF", resolution=100.0)
    print(f"Created {filename}")

def verify():
    pdf_name = "test.pdf"
    create_test_pdf(pdf_name)
    
    # Run the OCR script using the current python interpreter (which should have deps)
    cmd = [sys.executable, "ocr_script.py", pdf_name]
    print(f"Running: {' '.join(cmd)}")
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)
    
    txt_name = "test.txt"
    if os.path.exists(txt_name):
        with open(txt_name, 'r') as f:
            content = f.read()
            print("Output content:", content)
            if "Hello World" in content:
                print("SUCCESS: OCR verified.")
            else:
                print("FAILURE: Text 'Hello World' not found in output.")
    else:
        print("FAILURE: Output text file not created.")

if __name__ == "__main__":
    verify()
