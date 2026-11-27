from datetime import date

from django.db import models


class Student(models.Model):
    PROGRAMS = [
        ("BSIT", "BS Information Technology"),
        ("BSCS", "BS Computer Science"),
        ("BSBA", "BS Business Administration"),
        ("BSA", "BS Accountancy"),
        ("BSHM", "BS Hospitality Management"),
        ("BSTM", "BS Tourism Management"),
        ("BSCRIM", "BS Criminology"),
        ("BSED", "Bachelor of Secondary Education"),
        ("BEED", "Bachelor of Elementary Education"),
        ("BSPSY", "BS Psychology"),
        ("BSN", "BS Nursing"),
        ("BSE", "BS Engineering"),
    ]

    YEAR_LEVELS = [
        ("1st Year", "1st Year"),
        ("2nd Year", "2nd Year"),
        ("3rd Year", "3rd Year"),
        ("4th Year", "4th Year"),
    ]

    SEMESTERS = [
        ("1st Semester", "1st Semester"),
        ("2nd Semester", "2nd Semester"),
        ("Summer", "Summer"),
    ]

    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Officially Enrolled", "Officially Enrolled"),
        ("Incomplete", "Incomplete"),
    ]

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Prefer not to say", "Prefer not to say"),
    ]

    # Academic information
    student_number = models.CharField(max_length=20, unique=True, blank=True)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100)
    program = models.CharField(max_length=10, choices=PROGRAMS)
    year_level = models.CharField(max_length=20, choices=YEAR_LEVELS)
    academic_year = models.CharField(max_length=20, default="2026-2027")
    semester = models.CharField(max_length=20, choices=SEMESTERS, default="1st Semester")
    enrollment_status = models.CharField(
        max_length=30, choices=STATUS_CHOICES, default="Pending"
    )

    # Personal information
    birth_date = models.DateField()
    gender = models.CharField(max_length=30, choices=GENDER_CHOICES)
    nationality = models.CharField(max_length=100, default="Filipino")
    religion = models.CharField(max_length=100, blank=True)
    civil_status = models.CharField(max_length=50, default="Single")
    email = models.EmailField()
    contact_number = models.CharField(max_length=20)
    address = models.TextField()

    # Educational background
    previous_school = models.CharField(max_length=200)
    previous_school_address = models.TextField(blank=True)
    last_school_year = models.CharField(max_length=20, blank=True)
    last_grade_level = models.CharField(max_length=50, blank=True)

    # Parent / guardian information
    guardian_name = models.CharField(max_length=200)
    guardian_relationship = models.CharField(max_length=100)
    guardian_contact = models.CharField(max_length=20)
    guardian_address = models.TextField(blank=True)

    date_registered = models.DateField(default=date.today)

    def save(self, *args, **kwargs):
        if not self.student_number:
            super().save(*args, **kwargs)
            self.student_number = f"{self.date_registered.year}-{self.pk:04d}"
            super().save(update_fields=["student_number"])
        else:
            super().save(*args, **kwargs)

    @property
    def full_name(self):
        return " ".join(
            part for part in [self.first_name, self.middle_name, self.last_name] if part
        )

    def __str__(self):
        return f"{self.student_number} - {self.full_name}"

    class Meta:
        ordering = ["last_name", "first_name"]
