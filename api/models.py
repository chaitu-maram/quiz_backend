from django.db import models
from django.core.validators import RegexValidator
from django.contrib.auth.hashers import make_password, check_password


class Student(models.Model):
    name = models.CharField(max_length=255)
    dob = models.DateField()
    age = models.PositiveIntegerField()

    class_name = models.CharField(max_length=10)
    school = models.CharField(max_length=255)

    id_no = models.CharField(
        max_length=100,
        unique=True
    )

    phone_no = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^\d{10}$',
                message='Phone number must be exactly 10 digits.'
            )
        ]
    )

    password = models.CharField(max_length=255)

    address = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "students"
        ordering = ["-created_at"]

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.name