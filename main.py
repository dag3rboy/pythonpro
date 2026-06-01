import tkinter as tk
from tkinter import messagebox
from cooling import calcul_temperature

def calculer():

    try:

        # التحقق من الخانات الفارغة
        if (entry_T0.get()=="" or
            entry_Ta.get()=="" or
            entry_k.get()=="" or
            entry_t.get()==""):

            messagebox.showerror(
                "خطأ",
                "يرجى ملء جميع الخانات"
            )
            return

        T0 = float(entry_T0.get())
        Ta = float(entry_Ta.get())
        k = float(entry_k.get())
        t = float(entry_t.get())

        resultat = calcul_temperature(T0, Ta, k, t)

        label_result.config(
            text=f"درجة الحرارة = {resultat:.2f} °C",
            fg="green"
        )

    except ValueError:

        messagebox.showerror(
            "خطأ",
            "يرجى إدخال أرقام صحيحة فقط"
        )

# إنشاء النافذة
window = tk.Tk()
window.title("Newton Cooling Simulation")
window.geometry("450x350")
window.configure(bg="#f0f8ff")

# العنوان
title = tk.Label(
    window,
    text="محاكاة قانون نيوتن للتبريد",
    font=("Arial",16,"bold"),
    bg="#f0f8ff",
    fg="blue"
)

title.pack(pady=10)

# الإدخالات
tk.Label(window,text="درجة الحرارة الابتدائية T0",bg="#f0f8ff").pack()
entry_T0 = tk.Entry(window,width=25)
entry_T0.pack()

tk.Label(window,text="درجة حرارة الوسط Ta",bg="#f0f8ff").pack()
entry_Ta = tk.Entry(window,width=25)
entry_Ta.pack()

tk.Label(window,text="ثابت التبريد k",bg="#f0f8ff").pack()
entry_k = tk.Entry(window,width=25)
entry_k.pack()

tk.Label(window,text="الزمن t",bg="#f0f8ff").pack()
entry_t = tk.Entry(window,width=25)
entry_t.pack()

# زر الحساب
tk.Button(
    window,
    text="simulate",
    bg="blue",
    fg="white",
    font=("Arial",11,"bold"),
    command=calculer
).pack(pady=15)

# النتيجة
label_result = tk.Label(
    window,
    text="",
    font=("Arial",13,"bold"),
    bg="#f0f8ff"
)

label_result.pack()

window.mainloop()