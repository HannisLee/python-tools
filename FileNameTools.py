import os


def remove_filename_prefix(directory, prefix, recursive=True):
    """
    去除目录下所有文件的文件名中的特定前缀

    参数:
        directory (str): 要处理的目录路径
        prefix (str): 要去除的前缀
        recursive (bool): 是否递归处理子目录，默认为True

    返回:
        int: 实际重命名的文件数量
    """
    renamed_count = 0

    for root, _, files in os.walk(directory):
        for filename in files:
            if filename.startswith(prefix):
                old_path = os.path.join(root, filename)
                new_filename = filename[len(prefix):]

                # 跳过无效的新文件名
                if not new_filename:
                    print(f"警告: 去除前缀后文件名为空，跳过: {old_path}")
                    continue

                new_path = os.path.join(root, new_filename)

                # 避免文件名冲突
                if os.path.exists(new_path):
                    print(f"警告: 目标文件已存在，跳过: {new_path}")
                    continue

                # 执行重命名
                try:
                    os.rename(old_path, new_path)
                    print(f"已重命名: {old_path} -> {new_path}")
                    renamed_count += 1
                except Exception as e:
                    print(f"错误: 无法重命名 {old_path}: {str(e)}")

        if not recursive:
            break

    print(f"\n操作完成。共重命名了 {renamed_count} 个文件。")
    return renamed_count


if __name__ == "__main__":
    # 示例用法
    target_directory = r"D:\BaiduSyncdisk\李涵资料"  # 替换为你的目录路径
    prefix_to_remove = "扫描_"  # 替换为你要去除的前缀

    remove_filename_prefix(
        directory=target_directory,
        prefix=prefix_to_remove,
        recursive=True
    )