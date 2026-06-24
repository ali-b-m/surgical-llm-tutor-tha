
import os
import shutil

txt_folder = "AllTexts"
output_file = "Merged_files.txt"
saved_folder = "Merged_Text"


def combine_text_files(txt_folder, output_file):
    shutil.copy("D:\\QA_Doc_scraper_LLM\\V2\\Hand_Crafted_Guideline\\Document_consideration.txt", "D:\QA_Doc_scraper_LLM\V2\AllTexts")
    shutil.copy("D:\\QA_Doc_scraper_LLM\\V2\\PDFtoText_out\\THA_Literature.txt", "D:\QA_Doc_scraper_LLM\V2\AllTexts")
    if not os.path.exists(txt_folder):
        print(f"Folder '{txt_folder}' not found.")
        return
    txt_files = [f for f in os.listdir(txt_folder) if f.endswith(".txt")]
    if not txt_files:
        print(f"No text files found in the folder '{txt_folder}'.")
        return
    combined_text = ""
    for txt_file in txt_files:
        txt_path = os.path.join(txt_folder, txt_file)
        try:
            with open(txt_path, "r", encoding="utf-8") as f:
                text = f.read()
            combined_text += f"\n\n===== {txt_file} =====\n\n{text}\n"
        except Exception as e:
            print(f"Error processing {txt_file}: {e}")
    output_folder = saved_folder
    os.makedirs(output_folder, exist_ok=True)  # Create folder if it doesn't exist
    output_path = os.path.join(output_folder, output_file)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(combined_text)
    # print(f"Text from all text files in '{txt_folder}' saved in '{output_path}'.")


combine_text_files(txt_folder, output_file)

