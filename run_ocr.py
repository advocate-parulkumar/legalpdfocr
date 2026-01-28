import pytesseract
from pdf2image import convert_from_path
import os

def ocr_pdf(pdf_path, output_dir="output"):
    if not os.path.exists(pdf_path):
        print(f"Error: File {pdf_path} not found.")
        return

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    print(f"Processing {pdf_path}...")
    try:
        # Convert PDF to images
        images = convert_from_path(pdf_path)
    except Exception as e:
        print(f"Error converting PDF to images: {e}")
        print("Ensure poppler-utils is installed.")
        return

    # Get filename without extension
    filename = os.path.splitext(os.path.basename(pdf_path))[0]
    output_file = os.path.join(output_dir, filename + ".txt")
    
    try:
        with open(output_file, "w", encoding='utf-8') as f:
            for i, image in enumerate(images):
                print(f"OCRing page {i+1}/{len(images)}...")
                try:
                    text = pytesseract.image_to_string(image)
                    f.write(f"--- Page {i+1} ---\n")
                    f.write(text)
                    f.write("\n\n")
                except Exception as e:
                    print(f"Error OCRing page {i+1}: {e}")
                    f.write(f"--- Page {i+1} (Error) ---\n")
        
        print(f"OCR complete. Output saved to {output_file}")

    except Exception as e:
        print(f"Error writing to file: {e}")

if __name__ == "__main__":
    pdf_file = "Data/Defreezing Bank Accounts Government SOP.pdf"
    ocr_pdf(pdf_file)
