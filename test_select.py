from app.database.database import sessionLocal
from app.models.project import Project

session = sessionLocal()

projects = session.query(Project).all()

for p in projects:
    print("=" * 50)
    print(f"ID:           {p.id}")
    print(f"Проект:       {p.name}")
    print(f"Бенефициент:  {p.beneficiary}")
    print(f"Контрактор:   {p.contractor}")
    print(f"Програма:     {p.programme}")
    print(f"Бюджет:       {p.budget:,.2f} лв.")
    print(f"Статус:       {p.status}")
    print(f"Създаден:     {p.created_at}")

session.close()