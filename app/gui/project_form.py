import customtkinter as ctk
from tkinter import messagebox
from app.database.database import sessionLocal
from app.models.project import Project
from app.services.project_service import create_project, update_project


class ProjectForm(ctk.CTkToplevel):
    def __init__(self, parent, project=None, on_save=None):
        super().__init__(parent)

        self.project = project
        self.on_save = on_save


        self.title("Нов проект")
        self.geometry("500x600")

        self.grab_set()  # модален прозорец

        ctk.CTkLabel(self, text="Име на проекта").pack(pady=(20, 5))
        self.name_entry = ctk.CTkEntry(self, width=400)
        self.name_entry.pack()

        ctk.CTkLabel(self, text="Бенефициент").pack(pady=(15, 5))
        self.beneficiary_entry = ctk.CTkEntry(self, width=400)
        self.beneficiary_entry.pack()

        ctk.CTkLabel(self, text="Контрактор").pack(pady=(15, 5))
        self.contractor_entry = ctk.CTkEntry(self, width=400)
        self.contractor_entry.pack()

        ctk.CTkLabel(self, text="Програма").pack(pady=(15, 5))
        self.programme_entry = ctk.CTkEntry(self, width=400)
        self.programme_entry.pack()

        ctk.CTkLabel(self, text="Бюджет").pack(pady=(15, 5))
        self.budget_entry = ctk.CTkEntry(self, width=400)
        self.budget_entry.pack()

        ctk.CTkLabel(self, text="Статус").pack(pady=(15, 5))
        self.status_menu = ctk.CTkOptionMenu(
            self,
            values=[
                "Планиран",
                "В изпълнение",
                "Приключен",
                "Просрочен"
            ],
            width=400
        )
        self.status_menu.pack()

        if self.project:
            self.name_entry.insert(0, self.project.name or "")
            self.beneficiary_entry.insert(0, self.project.beneficiary or "")
            self.contractor_entry.insert(0, self.project.contractor or "")
            self.programme_entry.insert(0, self.project.programme or "")
            self.budget_entry.insert(0, str(self.project.budget or 0))
            self.status_menu.set(self.project.status or "Планиран")


        save_btn = ctk.CTkButton(
            self,
            text="Запази",
            command=self.save_project,
            width=200,
            height=40
        )
        save_btn.pack(pady=30)

    def save_project(self):
        try:
            data = {
                "name": self.name_entry.get(),
                "beneficiary": self.beneficiary_entry.get(),
                "contractor": self.contractor_entry.get(),
                "programme": self.programme_entry.get(),
                "budget": float(self.budget_entry.get() or 0),
                "status": self.status_menu.get()
            }

            if self.project:
                update_project(self.project.id, **data)
                messagebox.showinfo("Успех", "Проектът е обновен успешно!")
            else:
                create_project(
                    data["name"],
                    data["beneficiary"],
                    data["contractor"],
                    data["programme"],
                    data["budget"]
                )
                messagebox.showinfo("Успех", "Проектът е записан успешно!")

            if self.on_save:
                self.on_save()

            self.destroy()

        except Exception as e:
            messagebox.showerror("Грешка", str(e))