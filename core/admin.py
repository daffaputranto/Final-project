from django.contrib import admin
from .models import Category, Course, Lesson, Enrollment, Progress, Review, Wishlist

admin.site.register(Category)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Enrollment)
admin.site.register(Progress)
admin.site.register(Review)
admin.site.register(Wishlist)