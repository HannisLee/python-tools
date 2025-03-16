import re
import os

def extract_lines_with_numbers(log_file_path):
    # 用于匹配中括号内的数字的正则表达式
    pattern = r'\[\d+\]'

    # 用于存储符合条件的行
    matching_lines = []

    # 打开并读取文件
    with open(log_file_path, 'r') as file:
        for line in file:
            # 如果该行包含符合正则表达式的内容
            if re.search(pattern, line):
                matching_lines.append(line.strip())  # 去除首尾空白并添加到结果列表

    return matching_lines


def extract_avg_values_from_lines(matching_lines):
    # 用于匹配avg后面的数字的正则表达式
    pattern = r'avg: ([\d\.]+)'  # 匹配 "avg: " 后的数字

    # 创建一个二维列表来存储结果
    avg_values = [[0.0 for _ in range(8)] for _ in range(15)]

    line_number = 0
    for line in matching_lines:
        match = re.search(pattern, line)
        if match:
            # 提取avg的数字并转换为浮动类型
            avg_value = float(match.group(1))

            # 计算应放入二维列表中的位置
            row = line_number // 8  # 第一维度的索引
            col = line_number % 8  # 第二维度的索引

            # 将值存入二维列表
            avg_values[row][col] = avg_value

            line_number += 1  # 行号递增

    return avg_values


def extract_min_values_and_avg(avg_values):
    # 用于存储每行的最小值
    min_values = []

    # 遍历二维列表中的每一行，提取最小值
    for row in avg_values:
        min_value = min(row)  # 获取该行的最小值
        min_values.append(min_value)

    # 计算15个最小值的平均值
    avg_of_mins = sum(min_values) / len(min_values) if min_values else 0

    return min_values, avg_of_mins


def process_all_logs_in_directory(directory_path):
    # 获取文件夹中所有的log文件
    log_files = [f for f in os.listdir(directory_path) if f.endswith('.log')]

    all_min_values = []
    all_avg_of_mins = []

    # 遍历所有log文件
    for log_file in log_files:
        log_file_path = os.path.join(directory_path, log_file)

        # 提取符合条件的行
        matching_lines = extract_lines_with_numbers(log_file_path)

        # 提取 avg 值并存入二维列表
        avg_values = extract_avg_values_from_lines(matching_lines)

        # 提取最小值并计算平均值
        min_values, avg_of_mins = extract_min_values_and_avg(avg_values)

        # 保存每个文件的最小值及其平均值
        all_min_values.append(min_values)
        all_avg_of_mins.append(avg_of_mins)

        # 打印每个文件的结果
        print(f"文件 {log_file} 的15个最小值：", min_values)
        print(f"文件 {log_file} 的15个最小值的平均值：", avg_of_mins)

    return all_min_values, all_avg_of_mins
if __name__ == '__main__':
    process_all_logs_in_directory('.')