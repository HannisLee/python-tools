import os

def rename_videos(directory):
    # 支持的视频文件扩展名
    video_extensions = ['.mp4', '.avi', '.mkv', '.mov', '.flv', '.wmv']

    # 初始化计数器
    counter = 1

    # 递归遍历目录
    for root, dirs, files in os.walk(directory):
        for file in files:
            # 检查文件扩展名是否为视频文件
            if any(file.lower().endswith(ext) for ext in video_extensions):
                # 获取文件扩展名
                file_extension = os.path.splitext(file)[1]
                # 构建新文件名
                new_name = f"name-{counter}{file_extension}"
                # 构建旧文件路径和新文件路径
                old_file_path = os.path.join(root, file)
                new_file_path = os.path.join(root, new_name)
                # 重命名文件
                os.rename(old_file_path, new_file_path)
                print(f"Renamed: {file} -> {new_name}")
                # 增加计数器
                counter += 1

# 使用示例
target_directory = 'E:\WW\UnSeen\国产'
rename_videos(target_directory)