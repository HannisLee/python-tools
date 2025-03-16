import os
from PIL import Image


def convert_to_yolo_format(image_path, label_path, out_dir):
    # 确保输出文件夹存在
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    # 获取label_path目录中的所有txt文件
    label_files = [f for f in os.listdir(label_path) if f.endswith('.txt')]

    # 遍历所有label文件
    for label_file in label_files:
        # 获取文件名（不带扩展名）
        file_name = os.path.splitext(label_file)[0]

        # 获取对应图片的路径
        image_file = os.path.join(image_path, file_name + '.tif')

        # 尝试打开图片文件并获取图片的宽度和高度，跳过缺失的图片文件
        try:
            with Image.open(image_file) as img:
                img_width, img_height = img.size
        except FileNotFoundError:
            print(f"Warning: {image_file} not found, skipping...")
            continue

        # 读取txt标注文件并转换为YOLO格式
        label_file_path = os.path.join(label_path, label_file)
        with open(label_file_path, 'r') as f:
            lines = f.readlines()

        # 准备输出的YOLO格式的标注文件内容
        yolo_labels = []

        # 遍历每一行标注
        for line in lines:
            # 解析原始标注
            parts = line.strip().split()
            if len(parts) >= 4:
                x_center, y_center, width, height = map(float, parts[:4])

                # 归一化到YOLO格式
                x_center_normalized = x_center / img_width
                y_center_normalized = y_center / img_height
                width_normalized = width / img_width
                height_normalized = height / img_height

                # 将归一化的值添加到YOLO标注列表中（假设类别ID为0）
                yolo_labels.append(
                    f"0 {x_center_normalized} {y_center_normalized} {width_normalized} {height_normalized}\n")

        # 将转换后的YOLO标注写入输出文件夹
        if yolo_labels:
            out_label_file = os.path.join(out_dir, file_name + '.txt')
            with open(out_label_file, 'w') as out_f:
                out_f.writelines(yolo_labels)

if __name__ == '__main__':
    # 示例：提供图片路径、标注路径和输出目录
    image_path = r'D:\Dev\CVC-14\Night\FIR\NewTest\image'
    label_path = r'D:\Dev\CVC-14\Night\FIR\NewTest\Annotations'
    out_dir = r'D:\Dev\CVC-14\Night\FIR\NewTest\yolo_label'

    convert_to_yolo_format(image_path, label_path, out_dir)
