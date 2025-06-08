#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
from PyPDF2 import PdfReader, PdfWriter

# !/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from PyPDF2 import PdfReader, PdfWriter


def merge_pdfs_in_folder(folder_path):
    """
    合并指定文件夹中的所有PDF文件

    参数:
        folder_path (str): 包含PDF文件的文件夹路径

    输出:
        在指定文件夹中创建名为output.pdf的合并文件
    """
    # 构建输出文件路径
    output_path = os.path.join(folder_path, 'output.pdf')

    # 获取文件夹中所有的PDF文件
    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.pdf')]

    if not pdf_files:
        print(f"在 {folder_path} 中没有找到PDF文件")
        return False

    # 按文件名排序
    pdf_files.sort()

    # 创建一个PdfWriter对象用于输出
    pdf_writer = PdfWriter()

    # 遍历所有PDF文件并合并
    for pdf_file in pdf_files:
        full_path = os.path.join(folder_path, pdf_file)
        print(f"正在处理: {pdf_file}")

        try:
            # 打开PDF文件
            pdf_reader = PdfReader(full_path)

            # 将PDF文件的所有页面添加到输出
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                pdf_writer.add_page(page)

        except Exception as e:
            print(f"处理 {pdf_file} 时出错: {str(e)}")

    # 将合并后的PDF写入到输出文件
    try:
        with open(output_path, 'wb') as output_file:
            pdf_writer.write(output_file)
        print(f"已成功合并 {len(pdf_files)} 个PDF文件到 {output_path}")
        return True
    except Exception as e:
        print(f"写入合并PDF时出错: {str(e)}")
        return False
def split_pdf_by_pages(input_pdf_path):
    """
    将PDF文件的每一页导出为单独的PDF文件，保存在输入文件所在文件夹

    参数:
        input_pdf_path (str): 输入的PDF文件路径
    """
    # 读取PDF文件
    reader = PdfReader(input_pdf_path)
    total_pages = len(reader.pages)

    # 获取输入PDF的文件名（不带扩展名）和所在目录
    file_dir = os.path.dirname(input_pdf_path)
    file_name = os.path.splitext(os.path.basename(input_pdf_path))[0]

    # 遍历每一页
    for page_num in range(total_pages):
        writer = PdfWriter()
        writer.add_page(reader.pages[page_num])

        # 生成输出文件名（保存在同一目录）
        output_filename = f"{file_name}_page_{page_num + 1}.pdf"
        output_path = os.path.join(file_dir, output_filename)

        # 写入单个PDF文件
        with open(output_path, 'wb') as output_pdf:
            writer.write(output_pdf)

        print(f"已保存: {output_path}")

    print(f"\n完成！共分割了{total_pages}页。")


if __name__ == "__main__":
    # 输入PDF文件路径
    # input_pdf = r"D:\BaiduSyncdisk\李涵资料\temp\20250422220612143 - 副本.pdf"
    input_pdf_path = r"D:\BaiduSyncdisk\直考资料\我的学科资料\形式语言与自动机（哈工大）"

    # 将PDF文件的每一页导出为单独的PDF文件，保存在输入文件所在文件夹
    # split_pdf_by_pages(input_pdf)

    # 合并指定文件夹中的所有PDF文件
    merge_pdfs_in_folder(input_pdf_path)