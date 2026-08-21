from app.database.database import sessionLocal
from app.models.project import Project

session = sessionLocal()

project = Project(
    name="Реконструкция на довеждащ водопровод Перник",
    beneficiary="ВиК Перник",
    contractor="Аквавизия",
    programme="ОПОС 2021-2027",
    budget=12500000,
    status="Активен",
    description="Тестов запис за проверка на базата данни."
)

session.add(project)
session.commit()

print(f"Проектът е записан с ID: {project.id}")

session.close()