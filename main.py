import customtkinter as ctk
import platform
from app.gui.project_form import ProjectForm
from app.gui.project_list import ProjectListWindow

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("1000x650")
app.title("Infrastructure Project Manager")

# Заглавие
title = ctk.CTkLabel(
    app,
    text="Infrastructure Project Manager",
    font=("Arial", 24, "bold")
)
title.pack(pady=40)

subtitle = ctk.CTkLabel(
    app,
    text="Управление на инфраструктурни ВиК проект",
    font=("Arial", 14)
)

subtitle.pack(pady=(0,30))

# Централен панел
main_frame =ctk.CTkFrame(app, corner_radius=15)
main_frame.pack(padx=40, pady=20, fill="both", expand=True)

def not_implemented(name):
    print(f"[{name}] - функцията ще бъде реализирана")

def open_project_list():
    app.project_list_window = ProjectListWindow(app)

def open_project_form():
    app.project_form_window = ProjectForm(app)

buttons = [
    ("➕ Нов проект", open_project_form),
    ("📋 Всички проекти", open_project_list),
    ("🔍 Търсене", lambda: not_implemented("Търсене")),
    ("📊 Отчети", lambda: not_implemented("Отчети")),
    ("⚙ Настройки", lambda: not_implemented("Настройки")),
]

for text, command in buttons:
    btn = ctk.CTkButton(
        main_frame,
        text=text,
        command=command,
        width=300,
        height=50,
        font=("Arial", 16)
    )
    btn.pack(pady=12)

# Статус бар
python_version = platform.python_version()
system_name = platform.system()
status = ctk.CTkLabel(
    app,
    text=f"Версия 0.1 | Python {python_version} | {system_name}",
    font=("Arial", 11)
)
status.pack(side="bottom", pady=10)

app.mainloop()