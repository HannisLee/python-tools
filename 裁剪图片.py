import os
from PIL import Image


def batch_crop_images(directory, x, y, width, height):
    """
    批量裁剪目录下的所有图片

    参数:
    directory: 图片所在目录路径
    x: 左上角x坐标
    y: 左上角y坐标
    width: 裁剪宽度
    height: 裁剪高度
    """
    # 支持的图片格式
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif')

    try:
        # 遍历目录下的所有文件
        for filename in os.listdir(directory):
            # 检查文件是否为图片
            if filename.lower().endswith(image_extensions):
                # 构建完整的文件路径
                input_path = os.path.join(directory, filename)

                # 构建输出文件名（在原文件名前加上'cropped_'前缀）
                name, ext = os.path.splitext(filename)
                output_filename = f"cropped_{name}{ext}"
                output_path = os.path.join(directory, output_filename)

                # 打开并裁剪图片
                with Image.open(input_path) as img:
                    # 获取图片尺寸
                    img_width, img_height = img.size

                    # 计算裁剪区域的右下角坐标
                    right = x + width
                    bottom = y + height

                    # 确保裁剪区域不超出图片范围
                    crop_x = max(0, min(x, img_width))
                    crop_y = max(0, min(y, img_height))
                    crop_right = max(0, min(right, img_width))
                    crop_bottom = max(0, min(bottom, img_height))

                    # 裁剪图片
                    cropped_img = img.crop((crop_x, crop_y, crop_right, crop_bottom))

                    # 保存裁剪后的图片
                    cropped_img.save(output_path)
                    print(f"已裁剪: {filename} -> {output_filename}")

        print("所有图片裁剪完成！")

    except Exception as e:
        print(f"处理过程中出现错误: {str(e)}")

# 使用示例：
if __name__ == '__main__':
    batch_crop_images(r"D:\Desktop\新建文件夹\混淆矩阵\能更好的处理全局关系，\2"
                      , 170, 150, 320, 240)