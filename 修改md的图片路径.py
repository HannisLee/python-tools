import os
import re

def apply_image_link_fix(file_path: str, target_base: str):
    """
    读取单个 Markdown 文件，将所有图片链接替换为 target_base/文件名，
    无论原路径结构如何，只保留最后一部分（文件名）。
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 匹配标准 Markdown 图片：![alt](url)
    # 捕获 alt、整个 url，并从 url 中提取文件名（支持 % 编码、空格、中文等）
    pattern = r'(!\[[^\]]*\]\()([^)\n]+)(\))'

    def replacer(match):
        prefix = match.group(1)      # ![alt](
        old_url = match.group(2)     # 原始 URL，如 %E8%87%AA%E5%8A%A8/1000022314.jpg
        suffix = match.group(3)      # )

        # 提取文件名：取最后一个 '/' 或 '\' 之后的部分
        # 注意：URL 中可能包含 % 编码的斜杠，但通常不会，这里按字面分割
        filename = old_url.rstrip('/\\').split('/')[-1].split('\\')[-1]

        new_path = os.path.join(target_base, filename).replace(os.sep, '/')
        return f'{prefix}{new_path}{suffix}'

    new_content = re.sub(pattern, replacer, content)

    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    return False


def traverse_and_fix(root_dir: str, target_base: str):
    """
    递归遍历 root_dir 下所有 .md 文件，并对每个文件应用 apply_image_link_fix
    """
    for dirpath, _, filenames in os.walk(root_dir):
        for fname in filenames:
            if fname.endswith('.md'):
                file_path = os.path.join(dirpath, fname)
                if apply_image_link_fix(file_path, target_base):
                    print(f"Updated: {file_path}")


# 示例用法
if __name__ == "__main__":
    # root_directory = r"D:\BaiduSyncdisk\md"  # 你的 Markdown 文档根目录
    target_image_base = r"D:\BaiduSyncdisk\md\.image"  # 新的图片根路径
    # traverse_and_fix(root_directory, target_image_base)

    file_path = r"D:\BaiduSyncdisk\md\日本\自动机笔记.md"
    apply_image_link_fix(file_path,target_image_base)
