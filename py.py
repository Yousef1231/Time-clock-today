import tkinter as tk
from datetime import datetime

# دالة تحديث الوقت
def update_time():
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")  # ساعة:دقيقة:ثانية
    label.config(text=current_time)
    root.after(1000, update_time)  # تحديث كل ثانية

# واجهة التطبيق
root = tk.Tk()
root.title("ساعة الوقت الحالي")
root.geometry("300x150")
root.resizable(False, False)

label = tk.Label(root, font=("Arial", 40), fg="white", bg="black")
label.pack(expand=True, fill='both')

update_time()  # بدء التحديث
root.mainloop()
