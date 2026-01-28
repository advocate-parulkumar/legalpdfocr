import fitz  # PyMuPDF
import os

def extract_text_from_pdf(pdf_path, output_dir="output"):
    """Extract text from PDF and save to output directory"""
    if not os.path.exists(pdf_path):
        print(f"Error: File {pdf_path} not found.")
        return

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    print(f"Processing {pdf_path}...")
    
    try:
        # Open the PDF
        doc = fitz.open(pdf_path)
        
        # Get filename without extension
        filename = os.path.splitext(os.path.basename(pdf_path))[0]
        output_file = os.path.join(output_dir, filename + ".txt")
        
        # Extract text from all pages
        with open(output_file, "w", encoding='utf-8') as f:
            for page_num in range(len(doc)):
                page = doc[page_num]
                text = page.get_text()
                
                print(f"Extracting page {page_num + 1}/{len(doc)}...")
                
                f.write(f"--- Page {page_num + 1} ---\n")
                f.write(text)
                f.write("\n\n")
        
        doc.close()
        print(f"Text extraction complete. Output saved to {output_file}")
        print(f"Total pages processed: {len(doc)}")
        
    except Exception as e:
        print(f"Error processing PDF: {e}")

if __name__ == "__main__":
    pdf_file = "Data/Defreezing Bank Accounts Government SOP.pdf"
    extract_text_from_pdf(pdf_file)
