from rest_framework import serializers
from datetime import date
from .models import Student


class StudentSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=6
    )

    confirmPassword = serializers.CharField(
        write_only=True
    )

    class Meta:
        model = Student
        fields = [
            "id",
            "name",
            "dob",
            "age",
            "class_name",
            "school",
            "id_no",
            "phone_no",
            "password",
            "confirmPassword",
            "address",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "age",
            "created_at",
            "updated_at"
        ]

    def validate_dob(self, value):
        today = date.today()

        if value > today:
            raise serializers.ValidationError(
                "Date of birth cannot be in the future."
            )

        age = (
            today.year - value.year
            - ((today.month, today.day) < (value.month, value.day))
        )

        if age < 3:
            raise serializers.ValidationError(
                "Student must be at least 3 years old."
            )

        return value

    def validate_phone_no(self, value):
        if not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError(
                "Phone number must be exactly 10 digits."
            )
        return value

    def validate_class_name(self, value):
        valid_classes = [str(i) for i in range(4, 11)]

        if value not in valid_classes:
            raise serializers.ValidationError(
                f"Class must be one of {', '.join(valid_classes)}"
            )

        return value

    def validate(self, attrs):

        password = attrs.get("password")
        confirm_password = attrs.pop("confirmPassword")

        if password != confirm_password:
            raise serializers.ValidationError({
                "confirmPassword": "Passwords do not match."
            })

        dob = attrs.get("dob")

        if dob:
            today = date.today()

            attrs["age"] = (
                today.year - dob.year
                - ((today.month, today.day) < (dob.month, dob.day))
            )

        return attrs

    def create(self, validated_data):

        password = validated_data.pop("password")

        student = Student(**validated_data)
        student.set_password(password)
        student.save()

        return student


class StudentReadSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student

        fields = [
            "id",
            "name",
            "dob",
            "age",
            "class_name",
            "school",
            "id_no",
            "phone_no",
            "address",
            "created_at",
            "updated_at"
        ]