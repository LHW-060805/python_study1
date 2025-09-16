lt = []


def print_menu():
    print("----------------------------")
    print("学生管理系统V1.0")
    print(" 1:添加学生")
    print(" 2:删除学生")
    print(" 3:修改学生")
    print(" 4:查询学生")
    print(" 5:显示所有学生")
    print(" 6:退出系统")
    print("----------------------------")

def add_student():
    print("欢迎使用添加功能")
    name=input("请添加学生：")
    age=input("请添加年龄：")
    school=input("所在学校：")
    global lt
    student_add={
        "name":name,
        "age":age,
        "school":school
    }
    for student in lt:
        if student["name"] == name:
            print(f"提示：姓名「{name}」已存在，退出添加功能。")
            return
    lt.append(student_add)

    with open("student.txt","a",encoding="utf-8") as f:
        # 同时获取每个元素的位置和值
        for idx, student in enumerate(lt, start=1):
            # 定义每行的格式（可自定义字段顺序和分隔符）,start用来告诉
            line = f"{idx}. 姓名：{student['name']} | 年龄：{student['age']} | 学校：{student['school']}\n"
            f.write(line)
    print(f"学生{name}信息已成功添加！")



def delete_student():
    import re
    print("欢迎使用删除功能")
    name = input("请输入要删除的学生:").strip()
    global lt

    # 1. 从文件读取数据并解析为列表（修复格式）
    try:
        with open("student.txt", "r", encoding="utf-8") as f:
            content = f.readlines()

        # 解析文件内容为列表（提取姓名、年龄、学校）
        lt = []
        for line in content:
            # 使用正则表达式提取信息（适配之前的写入格式）
            match = re.match(r'\d+\. 姓名：(.*?) \| 年龄：(.*?) \| 学校：(.*?)\n', line)
            if match:
                lt.append({
                    "name": match.group(1),
                    "age": match.group(2),
                    "school": match.group(3)
                })
    except FileNotFoundError:
        print("学生信息文件不存在，无法删除")
        return
    except Exception as e:
        print(f"读取文件失败：{e}")
        return

    # 2. 遍历列表判断是否存在该学生
    index_to_delete = -1
    for i, student in enumerate(lt):
        if student["name"] == name:
            index_to_delete = i
            break

    if index_to_delete == -1:
        print(f"文件中不存在姓名为「{name}」的学生")
        return

    # 3. 执行删除操作
    deleted_student = lt.pop(index_to_delete)
    print(f"已成功删除学生：{deleted_student['name']}")

    # 4. 更新文件内容
    with open("student.txt", "w", encoding="utf-8") as f:
        for idx, student in enumerate(lt, start=1):
            line = f"{idx}. 姓名：{student['name']} | 年龄：{student['age']} | 学校：{student['school']}\n"
            f.write(line)

def modify_student():
    import re
    print("\n--- 修改学生信息 ---")
    name = input("请输入要修改的学生姓名：").strip()
    students = []

    # 1. 读取文件并解析
    try:
        with open("student.txt", "r", encoding="utf-8") as f:
            for line in f:
                # 匹配格式：序号. 姓名：XXX | 年龄：XXX | 学校：XXX
                m = re.match(r'\d+\. 姓名：(.*?) \| 年龄：(.*?) \| 学校：(.*?)\n', line)
                if m:
                    students.append({"name": m[1], "age": m[2], "school": m[3]})
    except FileNotFoundError:
        print("❌ 学生文件不存在")
        return

    # 2. 查找学生
    idx = next((i for i, s in enumerate(students) if s["name"] == name), -1)
    if idx == -1:
        print(f"❌ 未找到「{name}」")
        return

    # 3. 显示当前信息并输入新内容
    s = students[idx]
    print(f"\n当前信息：姓名：{s['name']}，年龄：{s['age']}，学校：{s['school']}")
    new_age = input(f"新年龄（回车不修改）：").strip()
    new_school = input(f"新学校（回车不修改）：").strip()

    # 4. 更新信息（验证年龄）
    if new_age and new_age.isdigit():
        students[idx]["age"] = new_age
    elif new_age:
        print("⚠️ 年龄格式错误，未修改")
    if new_school:
        students[idx]["school"] = new_school

    # 5. 写回文件
    with open("student.txt", "w", encoding="utf-8") as f:
        for i, s in enumerate(students, 1):
            f.write(f"{i}. 姓名：{s['name']} | 年龄：{s['age']} | 学校：{s['school']}\n")
    print("✅ 修改完成")





def select_student():
    """查询学生信息（从文件读取并查找）"""
    import re
    print("\n--- 查询学生信息 ---")
    name = input("请输入要查询的学生姓名：").strip()
    students = []

    # 1. 读取文件并解析
    try:
        with open("student.txt", "r", encoding="utf-8") as f:
            for line in f:
                m = re.match(r'\d+\. 姓名：(.*?) \| 年龄：(.*?) \| 学校：(.*?)\n', line)
                if m:
                    students.append({"name": m[1], "age": m[2], "school": m[3]})
    except FileNotFoundError:
        print("❌ 学生文件不存在")
        return

    # 2. 查找并显示学生信息
    found = [s for s in students if name.lower() in s["name"].lower()]  # 支持模糊查询（不区分大小写）

    if not found:
        print(f"❌ 未找到姓名包含「{name}」的学生")
        return

    # 3. 展示查询结果
    print(f"\n✅ 找到 {len(found)} 名匹配的学生：")
    for i, s in enumerate(found, 1):
        print(f"{i}. 姓名：{s['name']} | 年龄：{s['age']} | 学校：{s['school']}")


def select_all_students():
    """查询所有学生信息（从文件读取并全部展示）"""
    import re
    print("\n--- 查询所有学生信息 ---")
    students = []

    # 1. 读取文件并解析
    try:
        with open("student.txt", "r", encoding="utf-8") as f:
            for line in f:
                m = re.match(r'\d+\. 姓名：(.*?) \| 年龄：(.*?) \| 学校：(.*?)\n', line)
                if m:
                    students.append({"name": m[1], "age": m[2], "school": m[3]})
    except FileNotFoundError:
        print("❌ 学生文件不存在")
        return

    # 2. 展示所有学生信息
    if not students:
        print("📄 暂无学生信息")
        return

    print(f"\n✅ 共找到 {len(students)} 名学生：")
    for i, s in enumerate(students, 1):
        print(f"{i}. 姓名：{s['name']} | 年龄：{s['age']} | 学校：{s['school']}")
def main():
    while True:
        print_menu()
        choose=int(input("请输入你需要的功能："))
        if choose==1:
            add_student()
        elif choose==2:
            delete_student()
        elif choose==3:
            modify_student()
        elif choose==4:
            select_student()
        elif choose==5:
            select_all_students()
        elif choose==6:
            break

if __name__=="__main__":
    main()