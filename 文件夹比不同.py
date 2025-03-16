import os


def compare_directories(dir1, dir2):
    # 获取两个目录下的所有文件（包括文件夹中的文件）
    files_in_dir1 = set(os.listdir(dir1))
    files_in_dir2 = set(os.listdir(dir2))
    print(len(files_in_dir1), len(files_in_dir2))
    # 找出dir1中有而dir2中没有的文件
    only_in_dir1 = files_in_dir1 - files_in_dir2

    # 找出dir2中有而dir1中没有的文件
    only_in_dir2 = files_in_dir2 - files_in_dir1

    # 打印结果
    print(f"Files only in {dir1}:")
    for file in only_in_dir1:
        print(file)

    print(f"\nFiles only in {dir2}:")
    for file in only_in_dir2:
        print(file)


if __name__ == '__main__':
    dir1 = r'D:\Dev\CVC-14\Day\FIR\NewTest\yolo_label'
    dir2 = r'D:\Dev\CVC-14\Day\FIR\NewTest\yolo_label'

    compare_directories(dir1, dir2)
