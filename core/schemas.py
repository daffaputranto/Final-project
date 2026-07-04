from ninja import ModelSchema
from typing import List
from .models import Course, Category, Review

# Bentuk data Kategori
class CategorySchema(ModelSchema):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

# Bentuk data Review (Ulasan)
class ReviewSchema(ModelSchema):
    class Meta:
        model = Review
        fields = ['id', 'rating', 'comment', 'created_at']

# Bentuk data Kursus (dengan hubungan ke Kategori & Review)
class CourseSchema(ModelSchema):
    category: CategorySchema
    reviews: List[ReviewSchema] # Ini cara benar menghubungkannya

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'created_at']

# Tambahkan di bagian atas file
class WishlistSchema(ModelSchema):
    course: CourseSchema # Supaya muncul detail kursusnya juga
    class Meta:
        model = Wishlist
        fields = ['id', 'course', 'added_at']        