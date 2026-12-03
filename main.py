
from student import (
    add_student,
    show_students,
    search_student,
    delete_student,
    update_student
)

from statistics import statistics


def main():
    while True:
        print("\n===== 学生成绩管理系统 =====")
        print("1. 添加学生")
        print("2. 查看所有学生")
        print("3. 查询学生")
        print("4. 删除学生")
        print("5. 修改学生信息")
        print("6. 成绩统计")
        print("0. 退出系统")

        choice = input("请选择功能：")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            update_student()
        elif choice == "6":
            statistics()
        elif choice == "0":
            print("系统已退出。")
            break
        else:
            print("输入无效，请重新选择。")


if __name__ == "__main__":
    main()
