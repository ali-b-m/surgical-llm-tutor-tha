import os
import fitz  # PyMuPDF

pdf_folder   = "THA_Literature"
output_file  = "THA_Literature.txt"
saved_folder = "PDFtoText_out"

def combine_pdfs(pdf_folder, output_file):
    if not os.path.exists(pdf_folder):
        print(f"Folder '{pdf_folder}' not found.")
        return

    pdf_files = [f for f in os.listdir(pdf_folder) if f.lower().endswith(".pdf")]
    if not pdf_files:
        print("No PDF files found in the folder.")
        return

    combined_text = ""
    for pdf_file in pdf_files:
        pdf_path = os.path.join(pdf_folder, pdf_file)
        try:
            doc = fitz.open(pdf_path)
            combined_text += f"\n\n===== {pdf_file} =====\n\n"
            for page in doc:
                # extract each text block and insert double-newline between blocks
                blocks = page.get_text("blocks")
                for b in blocks:
                    block_text = b[4].strip()
                    if block_text:
                        combined_text += block_text + "\n\n"
            doc.close()
        except Exception as e:
            print(f"Error processing {pdf_file}: {e}")

    os.makedirs(saved_folder, exist_ok=True)
    output_path = os.path.join(saved_folder, output_file)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(combined_text)

combine_pdfs(pdf_folder, output_file)
