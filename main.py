import json
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Сервис успеваемости студентов")
DATA_FILE = Path("grades.json")


class GradeCreate(BaseModel):
    student_name: str = Field(..., min_length=1, description="ФИО студента")
    group: str = Field(..., min_length=1, description="Учебная группа")
    subject: str = Field(..., min_length=1, description="Предмет")
    grade: int = Field(..., ge=2, le=5, description="Оценка от 2 до 5")


def load_data() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(records: list[dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)


@app.post("/grades", status_code=201)
def add_grade(item: GradeCreate):
    records = load_data()
    new_record = item.model_dump()
    records.append(new_record)
    save_data(records)
    return {"message": "Оценка добавлена", "record": new_record}


@app.get("/students/{student_name}/average")
def get_student_average(student_name: str):
    records = load_data()
    student_grades = [r["grade"] for r in records if r["student_name"] == student_name]

    if not student_grades:
        raise HTTPException(status_code=404, detail="Оценки для студента не найдены")

    avg_grade = round(sum(student_grades) / len(student_grades), 2)
    return {
        "student_name": student_name,
        "grades": student_grades,
        "average_grade": avg_grade,
    }


@app.get("/reports/students")
def report_by_students():
    records = load_data()
    grouped: dict[str, dict] = {}

    for r in records:
        name = r["student_name"]
        if name not in grouped:
            grouped[name] = {
                "student_name": name,
                "group": r["group"],
                "grades": [],
            }
        grouped[name]["grades"].append(r["grade"])

    report = []
    for info in grouped.values():
        grades = info["grades"]
        report.append(
            {
                "student_name": info["student_name"],
                "group": info["group"],
                "grades_count": len(grades),
                "average_grade": round(sum(grades) / len(grades), 2),
            }
        )

    return {"students_report": report}


@app.get("/reports/groups")
def report_by_groups():
    records = load_data()
    groups: dict[str, list[int]] = {}

    for r in records:
        group = r["group"]
        groups.setdefault(group, []).append(r["grade"])

    report = []
    for group, grades in groups.items():
        report.append(
            {
                "group": group,
                "grades_count": len(grades),
                "average_grade": round(sum(grades) / len(grades), 2),
            }
        )

    return {"groups_report": report}