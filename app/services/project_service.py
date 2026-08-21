from app.database.database import sessionLocal
from app.models.project import Project
from sqlalchemy import or_


def search_projects(search_text="", status="Всички", min_budget=0):
    session = sessionLocal()

    try:
        query = session.query(Project)

        # Търсене по текст
        if search_text:
            pattern = f"%{search_text}%"

            query = query.filter(
                or_(
                    Project.name.ilike(pattern),
                    Project.beneficiary.ilike(pattern),
                    Project.contractor.ilike(pattern)
                )
            )

        # Филтър по статус
        if status != "Всички":
            query = query.filter(Project.status == status)

        # Минимален бюджет
        query = query.filter(Project.budget >= min_budget)

        return query.order_by(Project.id.desc()).all()

    finally:
        session.close()


def create_project(name, beneficiary, contractor, programme, budget):
    session = sessionLocal()

    try:
        project = Project(
            name=name,
            beneficiary=beneficiary,
            contractor=contractor,
            programme=programme,
            budget=budget,
            status="Планиран"
        )

        session.add(project)
        session.commit()
        session.refresh(project)

        return project

    finally:
        session.close()

def get_all_projects():
    session = sessionLocal()

    try:
        return session.query(Project).order_by(Project.id.desc()).all()

    finally:
        session.close()

def get_project_by_id(project_id):
    session = sessionLocal()

    try:
        return session.query(Project).filter(Project.id == project_id).first()

    finally:
        session.close()


def update_project(project_id, name, beneficiary, contractor,
                   programme, budget, status):
    session = sessionLocal()

    try:
        project = session.query(Project).filter(Project.id == project_id).first()

        if project:
            project.name = name
            project.beneficiary = beneficiary
            project.contractor = contractor
            project.programme = programme
            project.budget = budget
            project.status = status

            session.commit()
            session.refresh(project)

        return project

    finally:
        session.close()

def delete_project(project_id):
    session = sessionLocal()

    try:
        project = session.query(Project).filter(Project.id == project_id).first()

        if project:
            session.delete(project)
            session.commit()
            return True

        return False

    finally:
        session.close()