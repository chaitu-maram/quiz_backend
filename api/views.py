from rest_framework import generics, status
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer, StudentReadSerializer


class StudentListCreateView(generics.ListCreateAPIView):

    queryset = Student.objects.all()

    def get_serializer_class(self):
        if self.request.method == "POST":
            return StudentSerializer
        return StudentReadSerializer

    def create(self, request, *args, **kwargs):

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():

            student = serializer.save()

            return Response(
                {
                    "message": "Student registered successfully",
                    "data": StudentReadSerializer(student).data
                },
                status=status.HTTP_201_CREATED
            )

        print(serializer.errors)

        return Response(
            {
                "message": "Validation failed",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Student.objects.all()

    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return StudentSerializer
        return StudentReadSerializer
    



from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json
from .models import Student

@csrf_exempt
@require_POST
def login_view(request):
    try:
        data = json.loads(request.body)
        phone_no = data.get("phone_no", "").strip()
        password = data.get("password", "").strip()

        if not phone_no or not password:
            return JsonResponse({"error": "Phone number and password are required."}, status=400)

        try:
            student = Student.objects.get(phone_no=phone_no)
        except Student.DoesNotExist:
            return JsonResponse({"error": "Invalid Mobile Number or Password"}, status=401)

        if student.check_password(password):
            return JsonResponse({
                "message": "Login successful",
                "user": {
                    "id": student.id,
                    "name": student.name,
                    "phone_no": student.phone_no,
                    "class_name": student.class_name,
                    "school": student.school,
                }
            }, status=200)
        else:
            return JsonResponse({"error": "Invalid Mobile Number or Password"}, status=401)

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid request body"}, status=400)