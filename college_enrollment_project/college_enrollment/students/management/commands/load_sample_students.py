from datetime import date

from django.core.management.base import BaseCommand

from students.models import Student


class Command(BaseCommand):
    help = "Add fictional sample college students for dashboard testing."

    def handle(self, *args, **options):
        sample_students = [
            {
                "first_name": "Sofia", "middle_name": "Isabelle", "last_name": "Reyes",
                "program": "BSIT", "year_level": "2nd Year",
                "birth_date": date(2006, 4, 14), "gender": "Female",
                "email": "sofia.reyes@example.com", "contact_number": "09171234567",
                "address": "Biñan, Laguna", "previous_school": "Biñan Senior High School",
                "guardian_name": "Maria Reyes", "guardian_relationship": "Mother",
                "guardian_contact": "09181234567", "enrollment_status": "Officially Enrolled",
            },
            {
                "first_name": "Daniel", "middle_name": "Miguel", "last_name": "Santos",
                "program": "BSCS", "year_level": "1st Year",
                "birth_date": date(2007, 2, 10), "gender": "Male",
                "email": "daniel.santos@example.com", "contact_number": "09201234567",
                "address": "Santa Rosa, Laguna", "previous_school": "Santa Rosa National High School",
                "guardian_name": "Roberto Santos", "guardian_relationship": "Father",
                "guardian_contact": "09211234567", "enrollment_status": "Pending",
            },
            {
                "first_name": "Andrea", "middle_name": "Marie", "last_name": "Garcia",
                "program": "BSBA", "year_level": "3rd Year",
                "birth_date": date(2005, 8, 21), "gender": "Female",
                "email": "andrea.garcia@example.com", "contact_number": "09301234567",
                "address": "Cabuyao, Laguna", "previous_school": "Cabuyao Integrated National High School",
                "guardian_name": "Elena Garcia", "guardian_relationship": "Mother",
                "guardian_contact": "09311234567", "enrollment_status": "Officially Enrolled",
            },
            {
                "first_name": "Joshua", "middle_name": "Paul", "last_name": "Mendoza",
                "program": "BSCRIM", "year_level": "2nd Year",
                "birth_date": date(2006, 6, 15), "gender": "Male",
                "email": "joshua.mendoza@example.com", "contact_number": "09401234567",
                "address": "Calamba, Laguna", "previous_school": "Calamba National High School",
                "guardian_name": "Pedro Mendoza", "guardian_relationship": "Father",
                "guardian_contact": "09411234567", "enrollment_status": "Incomplete",
            },
        ]

        created = 0
        for data in sample_students:
            _, was_created = Student.objects.get_or_create(
                email=data["email"], defaults=data
            )
            created += int(was_created)

        self.stdout.write(self.style.SUCCESS(f"Added {created} sample student(s)."))
