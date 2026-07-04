from ninja import NinjaAPI
from ninja.security import django_auth
from django.shortcuts import get_object_or_404
from .models import Course, Wishlist, Lesson, Progress, Enrollment
from typing import List

api = NinjaAPI()

# --- 1. FITUR CURRICULUM & PROGRESS ---
@api.get("/courses/{course_id}/curriculum", tags=["Curriculum"], auth=django_auth)
def get_curriculum(request, course_id: int):
    course = get_object_or_404(Course, id=course_id)
    lessons = Lesson.objects.filter(course=course)
    
    # Hitung progres (Menggunakan request.auth sebagai user)
    total = lessons.count()
    completed = Progress.objects.filter(student=request.auth, lesson__course=course, is_completed=True).count()
    percentage = (completed / total * 100) if total > 0 else 0
    
    return {
        "course_title": course.title,
        "progress_percentage": round(percentage, 2),
        "lessons": [{"id": l.id, "title": l.title} for l in lessons]
    }

# --- 2. FITUR STUDENT DASHBOARD ---
@api.get("/dashboard", tags=["Dashboard"], auth=django_auth)
def get_dashboard(request):
    # Menggunakan request.auth (user yang login)
    enrollments = Enrollment.objects.filter(student=request.auth)
    
    dashboard_data = []
    for enr in enrollments:
        course = enr.course
        total = Lesson.objects.filter(course=course).count()
        completed = Progress.objects.filter(student=request.auth, lesson__course=course, is_completed=True).count()
        
        dashboard_data.append({
            "course_name": course.title,
            "progress": (completed / total * 100) if total > 0 else 0
        })
        
    return {"my_courses": dashboard_data}