import PyPDF2
from decimal import Decimal

def crop_pdf(input_pdf_path, left_top_x, left_top_y, right_bottom_x, right_bottom_y):
    # 打开PDF文件
    with open(input_pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        writer = PyPDF2.PdfWriter()

        # 获取第一页
        page = reader.pages[0]

        # 获取页面的原始尺寸
        original_width = float(page.mediabox.width)  # 转换为 float
        original_height = float(page.mediabox.height)  # 转换为 float

        # 计算裁剪框的坐标
        crop_left = original_width * left_top_x
        crop_top = original_height * (1 - left_top_y)
        crop_right = original_width * right_bottom_x
        crop_bottom = original_height * (1 - right_bottom_y)

        # 设置裁剪框
        page.mediabox.lower_left = (Decimal(str(crop_left)), Decimal(str(crop_bottom)))  # 转换回 Decimal
        page.mediabox.upper_right = (Decimal(str(crop_right)), Decimal(str(crop_top)))  # 转换回 Decimal

        # 将裁剪后的页面添加到写入器
        writer.add_page(page)

        # 保存裁剪后的PDF
        output_pdf_path = input_pdf_path.replace('.pdf', '_output.pdf')
        with open(output_pdf_path, 'wb') as output_file:
            writer.write(output_file)

        print(f"裁剪后的PDF已保存为: {output_pdf_path}")

# 示例调用
crop_pdf(r"D:\BaiduSyncdisk\李涵论文\vit.pdf", 0.2, 0.1, 0.8, 0.3)