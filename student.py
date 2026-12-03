
import json
import os

DATA_FILE = "data.json"


def load_students():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


students = load_students()


def save_students():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


def add_student():
    student_id = input("请输入学号：")

   
    for student in students:
        if student["id"] == student_id:
            print("该学号已经存在！")
            return

    name = input("请输入姓名：")
    math = float(input("请输入数学成绩："))
    english = float(input("请输入英语成绩："))

    student = {
        "id": student_id,
        "name": name,
        "math": math,
        "english": english
    }

    students.append(student)
    save_students()
    print("学生添加成功！")


def show_students():
    if not students:
        print("目前没有学生信息。")
        return

    for student in students:
        print(
            f"学号：{student['id']}，"
            f"姓名：{student['name']}，"
            f"数学：{student['math']}，"
            f"英语：{student['english']}"
        )


def search_student():
    student_id = input("请输入要查询的学号：")

    for student in students:
        if student["id"] == student_id:
            print("找到学生：", student)
            return

    print("没有找到该学生。")


def delete_student():
    student_id = input("请输入要删除的学号：")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students()
            print("删除成功！")
            return

    print("没有找到该学生。")


def update_student():
    student_id = input("请输入要修改的学生学号：")

    for student in students:
        if student["id"] == student_id:
            print("找到学生：", student)

            print("1. 修改姓名")
            print("2. 修改数学成绩")
            print("3. 修改英语成绩")

            choice = input("请选择修改内容：")

            if choice == "1":
                student["name"] = input("请输入新姓名：")
            elif choice == "2":
                student["math"] = float(input("请输入新数学成绩："))
            elif choice == "3":
                student["english"] = float(input("请输入新英语成绩："))
            else:
                print("无效选择！")
                return

            save_students()
            print("修改成功！")
            return

    print("没有找到该学生。")
