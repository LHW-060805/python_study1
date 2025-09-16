import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from PIL import Image, ImageTk  # 需要安装Pillow库：pip install pillow
import re
import os


class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("学生管理系统V1.0")
        self.root.geometry("900x600")
        self.root.resizable(True, True)

        # 学生数据列表
        self.lt = []

        # 创建主界面
        self.create_main_interface()

        # 加载数据
        self.load_data()

    def create_main_interface(self):
        # 创建菜单栏
        menubar = tk.Menu(self.root)

        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="退出", command=self.root.quit)
        menubar.add_cascade(label="文件", menu=file_menu)

        # 操作菜单
        operation_menu = tk.Menu(menubar, tearoff=0)
        operation_menu.add_command(label="添加学生", command=self.add_student)
        operation_menu.add_command(label="删除学生", command=self.delete_student)
        operation_menu.add_command(label="修改学生", command=self.modify_student)
        operation_menu.add_separator()
        operation_menu.add_command(label="查询学生", command=self.select_student)
        operation_menu.add_command(label="显示所有", command=self.select_all_students)
        menubar.add_cascade(label="操作", menu=operation_menu)

        self.root.config(menu=menubar)

        # 创建标题和图片区域
        title_frame = tk.Frame(self.root)
        title_frame.pack(pady=10)

        # 尝试加载图片
        try:
            # 这里使用示例图片路径，可替换为自己的图片
            if os.path.exists("school_logo.png"):
                img = Image.open("school_logo.png")
                img = img.resize((80, 80), Image.LANCZOS)  # 调整图片大小
                self.photo = ImageTk.PhotoImage(img)
                img_label = tk.Label(title_frame, image=self.photo)
                img_label.pack(side=tk.LEFT, padx=10)
        except Exception as e:
            print(f"图片加载提示: {e}")  # 图片不存在时仅打印提示，不影响程序运行

        # 标题文字
        title_label = tk.Label(title_frame, text="学生管理系统", font=("SimHei", 20, "bold"))
        title_label.pack(side=tk.LEFT, padx=10)

        # 创建操作按钮区域
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        buttons = [
            ("添加学生", self.add_student),
            ("删除学生", self.delete_student),
            ("修改学生", self.modify_student),
            ("查询学生", self.select_student),
            ("显示所有", self.select_all_students),
            ("退出系统", self.root.quit)
        ]

        for text, command in buttons:
            btn = tk.Button(button_frame, text=text, command=command,
                            width=15, height=2, font=("SimHei", 10))
            btn.pack(side=tk.LEFT, padx=5)

        # 创建学生列表显示区域
        self.create_treeview()

    def create_treeview(self):
        # 创建滚动条
        scrollbar = tk.Scrollbar(self.root)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # 创建Treeview
        columns = ("序号", "姓名", "年龄", "学校")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings",
                                 yscrollcommand=scrollbar.set)

        # 设置列宽和标题
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")

        self.tree.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
        scrollbar.config(command=self.tree.yview)

    def load_data(self):
        """从文件加载学生数据"""
        try:
            with open("student.txt", "r", encoding="utf-8") as f:
                content = f.readlines()

            self.lt = []
            for line in content:
                match = re.match(r'\d+\. 姓名：(.*?) \| 年龄：(.*?) \| 学校：(.*?)\n', line)
                if match:
                    self.lt.append({
                        "name": match.group(1),
                        "age": match.group(2),
                        "school": match.group(3)
                    })
            return True
        except FileNotFoundError:
            return False
        except Exception as e:
            messagebox.showerror("错误", f"读取文件失败：{str(e)}")
            return False

    def save_data(self):
        """保存学生数据到文件"""
        try:
            with open("student.txt", "w", encoding="utf-8") as f:
                for idx, student in enumerate(self.lt, start=1):
                    line = f"{idx}. 姓名：{student['name']} | 年龄：{student['age']} | 学校：{student['school']}\n"
                    f.write(line)
            return True
        except Exception as e:
            messagebox.showerror("错误", f"写入文件失败：{str(e)}")
            return False

    def refresh_treeview(self):
        """刷新表格数据"""
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)

        # 添加数据
        for idx, student in enumerate(self.lt, start=1):
            self.tree.insert("", tk.END, values=(
                idx,
                student["name"],
                student["age"],
                student["school"]
            ))

    def add_student(self):
        """添加学生"""
        # 创建添加窗口
        add_window = tk.Toplevel(self.root)
        add_window.title("添加学生")
        add_window.geometry("400x300")
        add_window.resizable(False, False)
        add_window.transient(self.root)
        add_window.grab_set()

        # 创建输入框
        tk.Label(add_window, text="姓名：", font=("SimHei", 12)).grid(row=0, column=0, padx=20, pady=15, sticky="e")
        name_entry = tk.Entry(add_window, font=("SimHei", 12), width=20)
        name_entry.grid(row=0, column=1, pady=15)

        tk.Label(add_window, text="年龄：", font=("SimHei", 12)).grid(row=1, column=0, padx=20, pady=15, sticky="e")
        age_entry = tk.Entry(add_window, font=("SimHei", 12), width=20)
        age_entry.grid(row=1, column=1, pady=15)

        tk.Label(add_window, text="学校：", font=("SimHei", 12)).grid(row=2, column=0, padx=20, pady=15, sticky="e")
        school_entry = tk.Entry(add_window, font=("SimHei", 12), width=20)
        school_entry.grid(row=2, column=1, pady=15)

        def confirm_add():
            name = name_entry.get().strip()
            age = age_entry.get().strip()
            school = school_entry.get().strip()

            if not name:
                messagebox.showerror("错误", "姓名不能为空")
                return

            # 检查姓名是否重复
            for student in self.lt:
                if student["name"] == name:
                    messagebox.showerror("错误", f"姓名「{name}」已存在")
                    return

            # 检查年龄是否为数字
            if not age.isdigit():
                messagebox.showerror("错误", "年龄必须是数字")
                return

            # 添加学生
            self.lt.append({
                "name": name,
                "age": age,
                "school": school
            })

            # 保存并刷新
            if self.save_data():
                messagebox.showinfo("成功", f"学生「{name}」添加成功")
                self.refresh_treeview()
                add_window.destroy()

        # 确认和取消按钮
        btn_frame = tk.Frame(add_window)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=20)

        tk.Button(btn_frame, text="确认", command=confirm_add, width=10).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="取消", command=add_window.destroy, width=10).pack(side=tk.LEFT, padx=10)

    def delete_student(self):
        """删除学生"""
        self.load_data()

        if not self.lt:
            messagebox.showinfo("提示", "暂无学生信息")
            return

        name = simpledialog.askstring("删除学生", "请输入要删除的学生姓名：")
        if not name:
            return

        # 查找学生
        index_to_delete = -1
        for i, student in enumerate(self.lt):
            if student["name"] == name:
                index_to_delete = i
                break

        if index_to_delete == -1:
            messagebox.showerror("错误", f"未找到姓名为「{name}」的学生")
            return

        # 确认删除
        if messagebox.askyesno("确认", f"确定要删除学生「{name}」吗？"):
            # 执行删除
            deleted_student = self.lt.pop(index_to_delete)

            # 保存并刷新
            if self.save_data():
                messagebox.showinfo("成功", f"已成功删除学生：{deleted_student['name']}")
                self.refresh_treeview()

    def modify_student(self):
        """修改学生信息"""
        self.load_data()

        if not self.lt:
            messagebox.showinfo("提示", "暂无学生信息")
            return

        name = simpledialog.askstring("修改学生", "请输入要修改的学生姓名：")
        if not name:
            return

        # 查找学生
        index_to_modify = -1
        for i, student in enumerate(self.lt):
            if student["name"] == name:
                index_to_modify = i
                break

        if index_to_modify == -1:
            messagebox.showerror("错误", f"未找到姓名为「{name}」的学生")
            return

        student = self.lt[index_to_modify]

        # 创建修改窗口
        modify_window = tk.Toplevel(self.root)
        modify_window.title("修改学生")
        modify_window.geometry("400x300")
        modify_window.resizable(False, False)
        modify_window.transient(self.root)
        modify_window.grab_set()

        # 显示当前信息
        tk.Label(modify_window, text="当前信息：", font=("SimHei", 12, "bold")).grid(row=0, column=0, columnspan=2,
                                                                                    pady=10, sticky="w", padx=20)
        tk.Label(modify_window, text=f"姓名：{student['name']}（不可修改）", font=("SimHei", 10)).grid(row=1, column=0,
                                                                                                    columnspan=2,
                                                                                                    sticky="w", padx=40)

        # 输入新信息
        tk.Label(modify_window, text="新年龄：", font=("SimHei", 12)).grid(row=2, column=0, padx=20, pady=15, sticky="e")
        age_entry = tk.Entry(modify_window, font=("SimHei", 12), width=20)
        age_entry.grid(row=2, column=1, pady=15)
        age_entry.insert(0, student["age"])

        tk.Label(modify_window, text="新学校：", font=("SimHei", 12)).grid(row=3, column=0, padx=20, pady=15, sticky="e")
        school_entry = tk.Entry(modify_window, font=("SimHei", 12), width=20)
        school_entry.grid(row=3, column=1, pady=15)
        school_entry.insert(0, student["school"])

        def confirm_modify():
            new_age = age_entry.get().strip()
            new_school = school_entry.get().strip()

            # 验证年龄
            if new_age and not new_age.isdigit():
                messagebox.showerror("错误", "年龄必须是数字")
                return

            # 更新信息
            if new_age:
                self.lt[index_to_modify]["age"] = new_age
            if new_school:
                self.lt[index_to_modify]["school"] = new_school

            # 保存并刷新
            if self.save_data():
                messagebox.showinfo("成功", f"学生「{name}」信息修改成功")
                self.refresh_treeview()
                modify_window.destroy()

        # 确认和取消按钮
        btn_frame = tk.Frame(modify_window)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=20)

        tk.Button(btn_frame, text="确认", command=confirm_modify, width=10).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="取消", command=modify_window.destroy, width=10).pack(side=tk.LEFT, padx=10)

    def select_student(self):
        """查询学生"""
        self.load_data()

        if not self.lt:
            messagebox.showinfo("提示", "暂无学生信息")
            return

        name = simpledialog.askstring("查询学生", "请输入要查询的学生姓名：")
        if not name:
            return

        # 查找学生
        found = [s for s in self.lt if name.lower() in s["name"].lower()]

        if not found:
            messagebox.showinfo("结果", f"未找到姓名包含「{name}」的学生")
            return

        # 显示查询结果
        result_window = tk.Toplevel(self.root)
        result_window.title("查询结果")
        result_window.geometry("600x400")
        result_window.transient(self.root)

        tk.Label(result_window, text=f"找到 {len(found)} 名匹配的学生：",
                 font=("SimHei", 12, "bold")).pack(pady=10)

        # 创建结果表格
        columns = ("序号", "姓名", "年龄", "学校")
        tree = ttk.Treeview(result_window, columns=columns, show="headings")

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120, anchor="center")

        for i, s in enumerate(found, 1):
            tree.insert("", tk.END, values=(i, s["name"], s["age"], s["school"]))

        tree.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)
        tk.Button(result_window, text="关闭", command=result_window.destroy).pack(pady=10)

    def select_all_students(self):
        """显示所有学生"""
        self.load_data()
        self.refresh_treeview()

        if not self.lt:
            messagebox.showinfo("提示", "暂无学生信息")


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()
