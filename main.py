import subprocess
import os

def compress_pdf(input_path, output_path, setting="/ebook"):
    # Đường dẫn tuyệt đối tới gswin64c.exe
    gs_path = r"C:\Program Files\gs\gs10.07.0\bin\gswin64c.exe"
    
    gs_command = [
        gs_path,
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        f"-dPDFSETTINGS={setting}",
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",
        "-dColorImageDownsampleType=/Bicubic",      # downsample kiểu Bicubic
        "-dColorImageResolution=150",               # giảm ảnh màu xuống 150 dpi
        "-dGrayImageDownsampleType=/Bicubic",
        "-dGrayImageResolution=150",                # giảm ảnh grayscale xuống 150 dpi
        "-dMonoImageDownsampleType=/Subsample",
        "-dMonoImageResolution=300",                # ảnh BW giữ 300 dpi
        f"-sOutputFile={output_path}",
        input_path
    ]
    
    try:
        subprocess.run(gs_command, check=True)
        print(f"File nén thành công: {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"Lỗi khi nén PDF: {e}")

# -----------------------------
# Thử nghiệm
# -----------------------------
# input_file = r"input\example.pdf"          # file đầu vào
# output_file = r"output\example_compressed_screen.pdf"  # file đầu ra
# compress_pdf(input_file, output_file, setting="/screen")

# # /screen	Web / email	Dung lượng nhỏ nhất, chất lượng thấp
# # /ebook	Xem trên máy	Dung lượng vừa, chất lượng tốt
# # /printer	In ấn	Chất lượng cao, dung lượng lớn hơn
# # /prepress	In ấn chuyên nghiệp	Chất lượng cao nhất, giữ màu chuẩn

# output_file2 = r"output\example_compressed_ebook.pdf" 
# compress_pdf(input_file, output_file2, setting="/ebook")

# output_file3 = r"output\example_compressed_printer.pdf" 
# compress_pdf(input_file, output_file3, setting="/printer")

# output_file4 = r"output\example_compressed_prepress.pdf" 
# compress_pdf(input_file, output_file4, setting="/prepress")

input_file_ocr = r"input\Test-OCR.pdf"  
output_file_ocr = r"output\Test-OCR.pdf"  # file đầu ra
compress_pdf(input_file_ocr, output_file_ocr, setting="/ebook")

