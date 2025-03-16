import os
from collections import Counter


def count_first_numbers_in_txt(path):
    # 创建一个Counter对象来统计数字出现的次数
    first_numbers_counter = Counter()

    # 获取所有txt文件
    txt_files = [f for f in os.listdir(path) if f.endswith('.txt')]

    # 遍历每个txt文件
    for txt_file in txt_files:
        file_path = os.path.join(path, txt_file)

        with open(file_path, 'r') as file:
            # 读取每一行
            for line in file:
                # 获取每行第一个数字（假设每行是以空格分隔）
                first_number = line.strip().split()[0]

                # 统计第一个数字的出现次数
                first_numbers_counter[first_number] += 1

    # 打印每个数字出现的次数
    for number, count in first_numbers_counter.items():
        print(f"Number {number} appears {count} times.")


def replace_number_in_txt_files(path, old_number, new_number):
    # 获取目录下所有txt文件
    txt_files = [f for f in os.listdir(path) if f.endswith('.txt')]

    # 遍历每个txt文件
    for txt_file in txt_files:
        file_path = os.path.join(path, txt_file)

        # 打开文件并读取所有内容
        with open(file_path, 'r') as file:
            lines = file.readlines()

        # 替换所有的数字16为3
        modified_lines = []
        for line in lines:
            modified_line = line.replace(str(old_number), str(new_number))
            modified_lines.append(modified_line)

        # 写回到同一个文件中
        with open(file_path, 'w') as file:
            file.writelines(modified_lines)

        print(f"Replaced {old_number} with {new_number} in {txt_file}")


if __name__ == '__main__':
    # path = r'D:\Dev\FLIR_ADAS_1_yolo\labels\val'
    # replace_number_in_txt_files(path, 16, 3)

    path = r'D:\Dev\FLIR_ADAS_1_yolo\labels\train'
    count_first_numbers_in_txt(path)
