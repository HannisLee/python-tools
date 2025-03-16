import os
import shutil

def move_videos(src_dir, dst_dir):
    # 支持的视频文件扩展名
    video_extensions = ['.mp4', '.avi', '.mkv', '.mov', '.flv', '.wmv']

    # 确保目标目录存在
    if not os.path.exists(dst_dir):
        os.makedirs(dst_dir)

    # 递归遍历源目录
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            # 检查文件扩展名是否为视频文件
            if any(file.lower().endswith(ext) for ext in video_extensions):
                # 构建源文件路径和目标文件路径
                src_file_path = os.path.join(root, file)
                dst_file_path = os.path.join(dst_dir, file)

                # 如果目标文件已存在，避免覆盖，可以在文件名后添加后缀
                counter = 1
                while os.path.exists(dst_file_path):
                    name, ext = os.path.splitext(file)
                    dst_file_path = os.path.join(dst_dir, f"{name}_{counter}{ext}")
                    counter += 1

                # 移动文件到目标目录
                shutil.move(src_file_path, dst_file_path)
                print(f"Moved: {src_file_path} -> {dst_file_path}")

# 使用示例
src_directory = '/path/to/source/directory'
dst_directory = '/path/to/destination/directory'
move_videos(src_directory, dst_directory)