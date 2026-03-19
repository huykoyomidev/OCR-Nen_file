# main_ocr_test.py
import os
from glob import glob
import ocrmypdf

# Thư mục đầu vào và đầu ra
input_folder = "input"   # chứa JPG, TIFF hoặc PDF image-only
output_folder = "output"

os.makedirs(output_folder, exist_ok=True)

# Ngôn ngữ OCR (tiếng Việt)
language = "vie"

# Lấy tất cả file JPG, TIFF, PDF trong thư mục đầu vào
file_extensions = ("*.jpg", "*.jpeg", "*.tif", "*.tiff", "*.pdf")
input_files = []
for ext in file_extensions:
    input_files.extend(glob(os.path.join(input_folder, ext)))

if not input_files:
    print("Không tìm thấy file để OCR!")
    exit()

for file_path in input_files:
    file_name = os.path.basename(file_path)
    output_pdf = os.path.join(output_folder, file_name.rsplit(".", 1)[0] + "-OCR.pdf")

    print(f"\n--- Xử lý file: {file_name} ---")
    try:
        ocrmypdf.ocr(
            file_path,
            output_pdf,
            language=language,
            force_ocr=True,    # bắt buộc OCR, tất cả các trang
            output_type="pdf", # PDF thông thường
            skip_text=False    # OCR tất cả trang
        )
        print(f"[OCR] Hoàn tất: {output_pdf}")
    except Exception as e:
        print(f"[OCR] Lỗi: {e}")

print("\n[Done] Tất cả file đã xử lý!")