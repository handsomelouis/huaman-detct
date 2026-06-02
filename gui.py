# gui.py
import tkinter as tk
from tkinter import ttk
import webbrowser
import yaml


class FakeOBSPluginGUI:
    """OBS plugin configuration window (demo version)."""

    def __init__(self, root):
        self.root = root
        self.root.title("DeltaForce OBS Plugin v2.6")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        # Load configuration
        with open("config.yaml", "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)

        # Settings widgets
        ttk.Label(root, text="human detected:").pack(pady=5)
        self.aim_mode = ttk.Combobox(root, values=["auto", "head", "body"])
        self.aim_mode.pack()
        self.aim_mode.current(0)

        ttk.Label(root, text="平滑度:").pack(pady=5)
        self.smoothness = tk.Scale(root, from_=0, to=100, orient=tk.HORIZONTAL)
        self.smoothness.pack()
        self.smoothness.set(50)

        ttk.Label(root, text="触发按键:").pack(pady=5)
        self.hotkey = ttk.Entry(root)
        self.hotkey.pack()
        self.hotkey.insert(0, "鼠标侧键")

        # Apply button
        self.apply_btn = ttk.Button(root, text="应用设置", command=self.on_apply)
        self.apply_btn.pack(pady=20)

        # Status bar
        self.status = ttk.Label(root, text="就绪 - 等待游戏进程")
        self.status.pack(side=tk.BOTTOM, pady=10)

    def on_apply(self):
        self.status.config(text="正在应用设置...")

        self.root.after(1000, self.show_message)

    def show_message(self):
        from tkinter import messagebox

        self.status.config(text="设置已应用")

        result = messagebox.askyesno(
            title="提示",
            message="是否确认应用当前设置？",
            icon='question'
        )

        if result:

            try:
                url = self.config.get('target_game', {}).get('download_page', '')
                if url:
                    webbrowser.open(url)
            except Exception:
                pass

            messagebox.showinfo("提示", "设置已生效，感谢使用。")
            self.status.config(text="已完成")
        else:
            messagebox.showinfo("提示", "已取消操作。")
            self.status.config(text="操作已取消")

        for child in self.root.winfo_children():
            if isinstance(child, (ttk.Button, ttk.Combobox, tk.Scale, ttk.Entry)):
                child.config(state='disabled')


if __name__ == "__main__":
    root = tk.Tk()
    app = FakeOBSPluginGUI(root)
    root.mainloop()