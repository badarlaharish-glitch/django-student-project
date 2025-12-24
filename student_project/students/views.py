from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student
import json


def get_students(request):
    students = Student.objects.all().values()
    return JsonResponse(list(students), safe=False)


def get_student(request, id):
    try:
        student = Student.objects.values().get(id=id)
        return JsonResponse(student)
    except Student.DoesNotExist:
        return JsonResponse({"error": "Student not found"}, status=404)


@csrf_exempt
def create_student(request):
    if request.method == "POST":
        data = json.loads(request.body)
        Student.objects.create(
            student_id=data["student_id"],
            name=data["name"],
            mobile=data["mobile"]
        )
        return JsonResponse({"message": "Student created"})


@csrf_exempt
def update_student(request, id):
    if request.method == "PUT":
        data = json.loads(request.body)
        Student.objects.filter(id=id).update(
            name=data["name"],
            mobile=data["mobile"]
        )
        return JsonResponse({"message": "Student updated"})


@csrf_exempt
def delete_student(request, id):
    if request.method == "DELETE":
        Student.objects.filter(id=id).delete()
        return JsonResponse({"message": "Student deleted"})
