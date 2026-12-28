from django.contrib import admin
from .models import Course,Lesson,Question,Enrollment,LessonProgress,AssessmentAttempt,Certificate
class LessonInline(admin.TabularInline):
    model=Lesson
    extra=0
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display=("title","order","level","is_published")
    list_editable=("order","is_published")
    prepopulated_fields={"slug":("title",)}
    inlines=[LessonInline]
@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display=("title","course","order","is_published")
    list_filter=("course","is_published")
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display=("prompt","lesson","course","correct_answer")
    list_filter=("course",)
admin.site.register([Enrollment,LessonProgress,AssessmentAttempt,Certificate])
