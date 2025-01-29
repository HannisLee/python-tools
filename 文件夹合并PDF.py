import os
from PyPDF2 import PdfMerger

# 定义文件夹路径
folder_path = r'D:\Dev\PythonTools\PDF'  # 替换为你的文件夹路径

# 获取文件夹内的所有PDF文件，按文件名排序
pdf_files = sorted([f for f in os.listdir(folder_path) if f.endswith('.pdf')])

# 创建PdfMerger对象
merger = PdfMerger()

# 合并PDF文件
for pdf in pdf_files:
    pdf_path = os.path.join(folder_path, pdf)  # 构造完整路径
    merger.append(pdf_path)

# 输出合并后的PDF文件
output_pdf_path = os.path.join(folder_path, 'output.pdf')
merger.write(output_pdf_path)
merger.close()

print(f"PDF文件已成功合并为 {output_pdf_path}")
