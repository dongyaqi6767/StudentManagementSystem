
from student import students


def statistics():
    if not students:
        print("目前没有学生信息，无法统计。")
        return

    math_scores = [student["math"] for student in students]
    english_scores = [student["english"] for student in students]

    print("===== 成绩统计 =====")

    print("数学成绩：")
    print(f"平均分：{sum(math_scores) / len(math_scores):.2f}")
    print(f"最高分：{max(math_scores)}")
    print(f"最低分：{min(math_scores)}")

    print("英语成绩：")
    print(f"平均分：{sum(english_scores) / len(english_scores):.2f}")
    print(f"最高分：{max(english_scores)}")
    print(f"最低分：{min(english_scores)}")
