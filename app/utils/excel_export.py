import pandas as pd
from tkinter import filedialog


def export_projects_to_excel(projects):
    if not projects:
        return False

    data = []

    for p in projects:
        data.append({
            "ID": p.id,
            "Проект": p.name,
            "Бенефициент": p.beneficiary,
            "Контрактор": p.contractor,
            "Програма": p.programme,
            "Бюджет": p.budget,
            "Статус": p.status,
            "Създаден": p.created_at.strftime("%d.%m.%Y %H:%M") if p.created_at else ""
        })

    df = pd.DataFrame(data)

    filename = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel files", "*.xlsx")],
        initialfile="projects_report.xlsx"
    )

    if not filename:
        return False

    with pd.ExcelWriter(filename, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Projects")

        worksheet = writer.sheets["Projects"]

        # Автоматична ширина на колоните
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:
                try:
                    max_length = max(max_length, len(str(cell.value)))
                except:
                    pass

            worksheet.column_dimensions[column_letter].width = min(max_length + 2, 50)

    return True
