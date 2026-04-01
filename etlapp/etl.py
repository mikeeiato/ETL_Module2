import csv
from .models import RawStudent, CleanStudent

def run_etl():
    RawStudent.objects.all().delete()

    with open("students.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            RawStudent.objects.create(
                student_id = row['id'],
                name       = row['name'],
                course     = row['course'],
            )

    raw_records = RawStudent.objects.all()
    cleaned = []

    for record in raw_records:
        name   = record.name.strip()   if record.name.strip()   else "Unknown"
        course = record.course.strip() if record.course.strip() else "Undeclared"

        cleaned.append(CleanStudent(
            student_id = record.student_id,
            name       = name,
            course     = course,
        ))

    CleanStudent.objects.all().delete()
    CleanStudent.objects.bulk_create(cleaned)