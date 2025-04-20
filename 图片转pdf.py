import os
from PIL import Image
from PyPDF2 import PdfWriter, PdfReader
import io

def convert_images_to_pdf(image_paths, output_pdf_path):
    """
    将一个或多个图片转换为PDF文件(使用PyPDF2和PIL)
    
    参数:
    image_paths (list): 图片文件路径列表
    output_pdf_path (str): 输出PDF文件路径
    
    返回:
    bool: 转换成功返回True，否则返回False
    """
    try:
        # 创建PDF写入器
        pdf_writer = PdfWriter()
        
        # 处理每张图片
        for img_path in image_paths:
            # 检查文件是否存在
            if not os.path.exists(img_path):
                print(f"警告: 找不到图片 {img_path}")
                continue
                
            # 打开图片
            img = Image.open(img_path)
            
            # 如果图片不是RGB模式（如RGBA或其他），转换为RGB
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # 创建一个字节流来保存临时PDF
            img_byte_arr = io.BytesIO()
            
            # 将图片保存为PDF到字节流
            img.save(img_byte_arr, format='PDF')
            
            # 将字节流的位置重置到开始
            img_byte_arr.seek(0)
            
            # 从字节流创建一个PDF读取器
            pdf_reader = PdfReader(img_byte_arr)
            
            # 将图片页面添加到PDF写入器
            pdf_writer.add_page(pdf_reader.pages[0])
        
        # 如果没有添加任何页面，返回False
        if len(pdf_writer.pages) == 0:
            print("错误: 没有有效的图片可以转换")
            return False
        
        # 将所有页面写入输出PDF文件
        with open(output_pdf_path, 'wb') as f:
            pdf_writer.write(f)
            
        print(f"成功创建PDF文件: {output_pdf_path}")
        return True
        
    except Exception as e:
        print(f"转换过程中出错: {e}")
        return False


def merge_pdfs(pdf_paths, output_pdf_path):
    """
    合并多个PDF文件为一个PDF
    
    参数:
    pdf_paths (list): PDF文件路径列表
    output_pdf_path (str): 输出PDF文件路径
    
    返回:
    bool: 合并成功返回True，否则返回False
    """
    try:
        # 创建PDF写入器
        pdf_writer = PdfWriter()
        
        # 遍历每个PDF文件
        for pdf_path in pdf_paths:
            # 检查文件是否存在
            if not os.path.exists(pdf_path):
                print(f"警告: 找不到PDF文件 {pdf_path}")
                continue
                
            # 创建PDF读取器
            pdf_reader = PdfReader(pdf_path)
            
            # 将所有页面添加到PDF写入器
            for page in pdf_reader.pages:
                pdf_writer.add_page(page)
        
        # 如果没有添加任何页面，返回False
        if len(pdf_writer.pages) == 0:
            print("错误: 没有有效的PDF可以合并")
            return False
        
        # 将所有页面写入输出PDF文件
        with open(output_pdf_path, 'wb') as f:
            pdf_writer.write(f)
            
        print(f"成功创建合并的PDF文件: {output_pdf_path}")
        return True
        
    except Exception as e:
        print(f"合并过程中出错: {e}")
        return False


# 使用示例
if __name__ == "__main__":
    # 单张图片转PDF
    convert_images_to_pdf(["E:\Photos\托业.jpg"], "output_single.pdf")
    
    # 多张图片合并为一个PDF（每张图片一页）
    # image_list = [r"D:\Dev\3.png", r"D:\Dev\4.png", r"D:\Dev\5.png",
    # r"D:\Dev\6.png",r"D:\Dev\7.png",r"D:\Dev\8.png",r"D:\Dev\9.png"]
    # convert_images_to_pdf(image_list, "output_multiple.pdf")
    #
    # 合并多个PDF文件
    # pdf_list = ["document1.pdf", "document2.pdf"]
    # merge_pdfs(pdf_list, "merged_documents.pdf")