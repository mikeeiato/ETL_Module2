from django.db import models

class RawStudent(models.Model):
    student_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)

    def __str__(self):
        return self.student_id


class CleanStudent(models.Model):
    student_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)

    def __str__(self):
        return self.name