import customtkinter as ctk
from tkinter import ttk, messagebox
from app.gui.project_form import ProjectForm
from app.services.project_service import (
    get_all_projects,
    get_project_by_id,
    delete_project,
    search_projects
)
from app.utils.excel_export import export_projects_to_excel

class ProjectListWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("Всички проекти")
        self.geometry("1050x550")
        self.focus()
        self.grab_set()

        title = ctk.CTkLabel(
            self,
            text="Всички проекти",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        # Панел за филтри
        filter_frame = ctk.CTkFrame(self)
        filter_frame.pack(fill="x", padx=20, pady=(0, 10))

        # Търсене
        ctk.CTkLabel(filter_frame, text="Търсене:").pack(side="left", padx=(10, 5))

        self.search_entry = ctk.CTkEntry(filter_frame, width=220)
        self.search_entry.pack(side="left", padx=5)

        # Статус
        ctk.CTkLabel(filter_frame, text="Статус:").pack(side="left", padx=(15, 5))

        self.status_filter = ctk.CTkOptionMenu(
            filter_frame,
            values=[
                "Всички",
                "Планиран",
                "В изпълнение",
                "Приключен",
                "Просрочен"
            ],
            width=150
        )
        self.status_filter.pack(side="left", padx=5)

        # Минимален бюджет
        ctk.CTkLabel(filter_frame, text="Мин. бюджет:").pack(side="left", padx=(15, 5))

        self.min_budget_entry = ctk.CTkEntry(filter_frame, width=120, placeholder_text="0")
        self.min_budget_entry.pack(side="left", padx=5)

        # Бутони
        search_btn = ctk.CTkButton(
            filter_frame,
            text="Филтрирай",
            command=self.apply_filters,
            width=110
        )
        search_btn.pack(side="left", padx=(15, 5))

        clear_btn = ctk.CTkButton(
            filter_frame,
            text="Изчисти",
            command=self.clear_filters,
            width=110
        )
        clear_btn.pack(side="left", padx=5)




        # Frame за таблицата
        table_frame = ctk.CTkFrame(self)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = ("id", "name", "beneficiary",
                   "contractor", "budget", "status")

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Проект")
        self.tree.heading("beneficiary", text="Бенефициент")
        self.tree.heading("contractor", text="Контрактор")
        self.tree.heading("budget", text="Бюджет")
        self.tree.heading("status", text="Статус")

        self.tree.column("id", width=50, anchor="center")
        self.tree.column("name", width=250)
        self.tree.column("beneficiary", width=180)
        self.tree.column("contractor", width=180)
        self.tree.column("budget", width=120, anchor="e")
        self.tree.column("status", width=100, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        button_frame = ctk.CTkFrame(self)
        button_frame.pack(pady=10, fill="x", padx=20)

        refresh_btn = ctk.CTkButton(
            button_frame,
            text="Обнови",
            command=self.load_projects,
            width=120
        )
        refresh_btn.pack(side="left", padx=5)

        delete_btn = ctk.CTkButton(
            button_frame,
            text="Изтрий",
            command=self.delete_selected_project,
            width=120,
            fg_color="#C0392B",
            hover_color="#A93226"
        )
        delete_btn.pack(side="left", padx=5)

        export_btn = ctk.CTkButton(
            button_frame,
            text="Експорт Excel",
            command=self.export_to_excel,
            width=140
        )
        export_btn.pack(side="left", padx=5)


        # Статистика
        self.stats_label = ctk.CTkLabel(
            self,
            text="Проекти: 0 | Общ бюджет: 0.00 лв.",
            font=("Arial", 12)
        )
        self.stats_label.pack(pady=(0, 10))

        # Зареждане на данните
        self.load_projects()

        # Double click за редакция
        self.tree.bind("<Double-1>", self.open_selected_project)



    def load_projects(self):
        projects = get_all_projects()
        self.display_projects(projects)


    def open_selected_project(self, event):
        selected = self.tree.selection()

        if not selected:
            return

        item = self.tree.item(selected[0])
        project_id = item["values"][0]

        project = get_project_by_id(project_id)

        if project:
            self.edit_window = ProjectForm(
                self,
                project=project,
                on_save=self.load_projects
            )


    def delete_selected_project(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Няма избран проект",
                "Моля, изберете проект за изтриване."
            )
            return

        item = self.tree.item(selected[0])
        project_id = item["values"][0]
        project_name = item["values"][1]

        confirm = messagebox.askyesno(
            "Потвърждение",
            f"Сигурни ли сте, че искате да изтриете проекта:\\n\\n{project_name}?"
        )

        if confirm:
            if delete_project(project_id):
                messagebox.showinfo("Успех", "Проектът е изтрит успешно.")
                self.load_projects()
            else:
                messagebox.showerror("Грешка", "Проектът не беше намерен.")

    def display_projects(self, projects):
        self.current_projects = projects
        # Изчиства таблицата
        for item in self.tree.get_children():
            self.tree.delete(item)

        total_budget = 0

        for p in projects:
            budget = p.budget or 0
            total_budget += budget

            budget_text = f"{budget:,.2f}".replace(",", " ")

            self.tree.insert("", "end", values=(
                p.id,
                p.name,
                p.beneficiary,
                p.contractor,
                f"{budget_text} лв.",
                p.status
            ))
        total_budget_text = f"{total_budget:,.2f}".replace(",", " ")

        planned = sum(1 for p in projects if p.status == "Планиран")
        active = sum(1 for p in projects if p.status == "В изпълнение")
        completed = sum(1 for p in projects if p.status == "Приключен")
        overdue = sum(1 for p in projects if p.status == "Просрочен")

        self.stats_label.configure(
            text=(
                f"Проекти: {len(projects)} | Общ бюджет: {total_budget_text} лв."
                f"Общо: {len(projects)} | "
                f"Планирани: {planned} | "
                f"Активни: {active} | "
                f"Приключени: {completed} | "
                f"Просрочени: {overdue}"
        ))

    def apply_filters(self):
        search_text = self.search_entry.get().strip()
        status = self.status_filter.get()

        try:
            min_budget = float(self.min_budget_entry.get() or 0)
        except ValueError:
            min_budget = 0

        projects = search_projects(
            search_text=search_text,
            status=status,
            min_budget=min_budget
        )

        self.display_projects(projects)

    def clear_filters(self):
        self.search_entry.delete(0, "end")
        self.status_filter.set("Всички")
        self.min_budget_entry.delete(0, "end")

        self.load_projects()

    def export_to_excel(self):
        if not hasattr(self, "current_projects") or not self.current_projects:
            messagebox.showwarning(
                "Няма данни",
                "Няма проекти за експортиране."
            )
            return

        success = export_projects_to_excel(self.current_projects)

        if success:
            messagebox.showinfo(
                "Успех",
                "Excel файлът беше създаден успешно."
            )