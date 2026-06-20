import tkinter as tk
from tkinter import messagebox as msb
import random 

class main():

    def __init__(self, root):
        self.root = root
        self.root.title("最伟大的查询系统")
        self.root.geometry("800x500")

        self.user_list = [
            "蔡俊熙", "叶文勋", "刘钦举", "刘学沂", "庞明", 
            "郭旭", "彭建国", "张启源", "唐逸轩", "张荣阳", 
            "张子潇", "杨广辉", "杨阳", "陈泽涛", "孙钦宇", 
            "蒙烨昌", "陈正源", "陈煦程", "陈永钿", "王开来", 
            "范笑川", "周基坤", "余承庭", "颜翼深", "刘启轩", 
            "岳思瀚", "高晨羽", "杨淏哲", "吴启轩", "陈煦程",
            "陈煦程", "陈煦程", "陈煦程", "陈煦程", "陈煦程",
             "陈煦程", "陈煦程", "陈煦程","周基坤","周基坤",
             "周基坤","周基坤","周基坤","周基坤","周基坤",
        ]
        
        self.create_widgets()

    def create_widgets(self):
        self.showtext("欢迎进入查询系统", "宋体", 25, 270, 40)
        self.showtext("这里可以查询【谁是GAY】和【谁是屁眼】", "Microsoft YaHei", 10, 280, 100)
        self.showbutton("点我查询谁是GAY", self.option_query_gay, "#FF6348", 160, 200)
        self.showbutton("点我查询谁是屁眼", self.option_query_asshole, "#1E90FF", 450, 200)

    def showtext(self, text, font, size, x, y):
        label = tk.Label(self.root, text=text, font=(font, size))
        label.place(x=x, y=y)

    def showbutton(self, text, cmd, color, x, y):
        button = tk.Button(self.root,
            text=text,
            font=("Microsoft YaHei", 16, "bold"),
            bg=color,
            fg="white",
            command=cmd)
        button.place(x=x, y=y)

    def option_query_gay(self):
        if not self.user_list:
            return

        new_window = tk.Toplevel(self.root)
        new_window.title("正在检测谁是GAY...")
        new_window.geometry("500x350") 
        new_window.resizable(False, False)
        
        name_label = tk.Label(new_window, text="初始化...", font=("Microsoft YaHei", 48, "bold"), fg="#FF6348")
        name_label.pack(expand=True) 
        
        def flash_name(count):
            if count < 15:  
                random_person = random.choice(self.user_list)
                name_label.config(text=random_person)
                self.root.after(80, lambda: flash_name(count + 1))
            else:  
                lucky_guy = random.choice(self.user_list)
                name_label.config(text=lucky_guy, fg="#D32F2F") 
                msb.showinfo("检测完毕", f"经过深度检测\n【{lucky_guy}】是 Gay！")
                new_window.destroy() 

        flash_name(0)

    def option_query_asshole(self):
        if not self.user_list:
            return

        new_window2 = tk.Toplevel(self.root)
        new_window2.title("正在检测谁是屁眼...")
        new_window2.geometry("500x350") 
        new_window2.resizable(False, False)
        
     
        name_label = tk.Label(new_window2, text="初始化...", font=("Microsoft YaHei", 48, "bold"), fg="#1E90FF")
        name_label.pack(expand=True) 
        
        def flash_name(count):
            if count < 15:  
                random_person = random.choice(self.user_list)
                name_label.config(text=random_person)
                self.root.after(80, lambda: flash_name(count + 1))
            else:   
                lucky_guy = random.choice(self.user_list)
                name_label.config(text=lucky_guy, fg="#D32F2F") 
                msb.showinfo("检测完毕", f"经过深度检测\n【{lucky_guy}】是屁眼！")
                new_window2.destroy() 

        flash_name(0)


if __name__ == "__main__":
    root = tk.Tk()
    app = main(root)
    root.resizable(False, False)
    root.mainloop()