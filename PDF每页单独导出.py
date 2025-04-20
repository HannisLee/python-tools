import os
from PyPDF2 import PdfReader, PdfWriter

def split_pdf_to_pages(input_pdf_path, output_folder, page_names):
    """
    将 PDF 文件的每一页导出为单独的 PDF 文件，并使用指定的名称。
    如果 page_names 长度不足，超出部分使用默认名称（如 1.pdf, 2.pdf 等）。

    :param input_pdf_path: 输入的 PDF 文件路径
    :param output_folder: 输出文件夹路径
    :param page_names: 包含每个页面名称的字符串列表
    """
    # 确保输出文件夹存在
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 读取 PDF 文件
    reader = PdfReader(input_pdf_path)
    total_pages = len(reader.pages)

    # 遍历每一页
    for page_num in range(total_pages):
        writer = PdfWriter()
        writer.add_page(reader.pages[page_num])

        # 如果 page_names 中有对应的名称，则使用；否则使用默认名称
        if page_num < len(page_names):
            page_name = page_names[page_num]
        else:
            page_name = str(page_num + 1)  # 默认名称从 1 开始

        # 生成输出文件路径
        output_file_path = os.path.join(output_folder, f"{page_name}.pdf")

        # 写入单独的 PDF 文件
        with open(output_file_path, "wb") as output_pdf:
            writer.write(output_pdf)

        print(f"已导出: {output_file_path}")

    print(f"所有页面已导出到: {output_folder}")


def crop_pdf(input_pdf_path, width_percent, height_percent):
    """
    裁剪单页 PDF 文件，并覆盖原来的文件。

    :param input_pdf_path: 输入的 PDF 文件路径
    :param width_percent: 裁剪后的宽度百分比（例如 0.8 表示裁剪为原来的 80% 宽度）
    :param height_percent: 裁剪后的高度百分比（例如 0.6 表示裁剪为原来的 60% 高度）
    """
    # 读取 PDF 文件
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()

    # 只处理第一页（单页）
    page = reader.pages[0]

    # 获取页面尺寸
    page_width = float(page.mediabox.width)
    page_height = float(page.mediabox.height)

    # 计算裁剪后的尺寸
    new_width = page_width * width_percent
    new_height = page_height * height_percent

    # 计算裁剪的边距
    width_margin = (page_width - new_width) / 2
    height_margin = (page_height - new_height) / 2

    # 设置裁剪后的页面尺寸
    page.mediabox.left += width_margin
    page.mediabox.right -= width_margin
    page.mediabox.bottom += height_margin
    page.mediabox.top -= height_margin

    # 将裁剪后的页面添加到新的 PDF
    writer.add_page(page)

    # 覆盖原来的文件
    with open(input_pdf_path, "wb") as output_pdf:
        writer.write(output_pdf)

    print(f"PDF 文件已裁剪并覆盖: {input_pdf_path}")


def main1():
    # 示例调用
    input_pdf_path = r"D:\BaiduSyncdisk\李涵论文\大论文\大论文.pdf"  # 输入的 PDF 文件路径
    output_folder = r"D:\BaiduSyncdisk\李涵论文\大论文\大论文pdf导出"  # 输出文件夹路径
    page_names = ["filrv1",
                  "filrv2",
                  "llvip",
                  "resnet18",
                  "residual_block",
                  "bottleneck",
                  "structure",
                  "LSH",
                  "milk_cat",
                  "Frep",
                  "FlashAttention",
                  "RepBN",
                  "heatmap_repbn",
                  "heatmap_frep1",
                  "heatmap_frep2",
                  "Main",
                  "LCRM",
                  "ASFM",
                  "Heatmap1",
                  "Heatmap2",
                  "erf",
                  "conv_process",
                  "pool",
                  "multi_head_attention",
                  "CNN",
                  "vit",
                  ]  # 每个页面的名称

    # 导出每一页为单独的 PDF
    split_pdf_to_pages(input_pdf_path, output_folder, page_names)

    # 维护每个 PDF 文件的裁剪参数
    crop_params = {
        "filrv1.pdf": (0.62, 0.58),
        "filrv2.pdf": (0.62, 0.58),
        "llvip.pdf": (0.62, 0.58),
        "resnet18.pdf": (0.7, 0.85),
        "residual_block.pdf": (0.2, 0.68),
        "bottleneck.pdf": (0.7, 0.5),
        "structure.pdf": (0.65, 0.85),
        "LSH.pdf": (0.7, 0.7),
        "milk_cat.pdf": (0.8, 0.8),
        "Frep.pdf": (0.8, 0.6),
        "FlashAttention.pdf": (0.5, 0.7),
        "RepBN.pdf": (0.95, 0.45),
        "heatmap_repbn.pdf": (0.85, 0.85),
        "heatmap_frep1.pdf": (0.85, 0.85),
        "heatmap_frep2.pdf": (0.85, 0.85),
        "Main.pdf": (0.99, 0.55),
        "LCRM.pdf": (0.95, 0.9),
        "ASFM.pdf": (0.95, 0.9),
        "Heatmap1.pdf": (0.85, 0.85),
        "Heatmap2.pdf": (0.85, 0.85),
        "erf.pdf": (0.95, 0.7),
        "conv_process.pdf": (0.95, 0.6),
        "pool.pdf": (0.45, 0.4),
        "multi_head_attention.pdf": (0.95, 0.7),
        "CNN.pdf": (0.95, 0.77 ),
        "vit.pdf": (0.99, 0.95),
        # 其他文件的裁剪参数
    }

    # 对每个 PDF 文件进行裁剪
    for pdf_name, (width_percent, height_percent) in crop_params.items():
        pdf_path = os.path.join(output_folder, pdf_name)
        if os.path.exists(pdf_path):
            crop_pdf(pdf_path, width_percent, height_percent)
        else:
            print(f"文件不存在: {pdf_path}")


if __name__ == '__main__':
    main1()