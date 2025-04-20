import os
from PyPDF2 import PdfReader, PdfWriter

# 设置文件夹路径
folder_path = r'D:\BaiduSyncdisk\直考资料\形式语言与自动机（哈工大）\1'

# 获取文件夹内所有的PDF文件，并按字母序排序
pdf_files = [f for f in os.listdir(folder_path) if f.endswith('.pdf')]
pdf_files.sort()

# 创建PdfWriter对象，用于写入合并后的PDF
pdf_writer = PdfWriter()

# 遍历所有PDF文件并添加页面
for pdf_file in pdf_files:
    pdf_path = os.path.join(folder_path, pdf_file)
    pdf_reader = PdfReader(pdf_path)

    # 添加每一页到合并文件
    for page_num in range(len(pdf_reader.pages)):
        page = pdf_reader.pages[page_num]
        pdf_writer.add_page(page)

# 保存合并后的PDF文件
output_pdf_path = os.path.join(folder_path, 'merged_output.pdf')
with open(output_pdf_path, 'wb') as output_pdf:
    pdf_writer.write(output_pdf)

print(f"所有PDF文件已成功合并并保存为：{output_pdf_path}")
