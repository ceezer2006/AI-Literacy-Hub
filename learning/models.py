from django.conf import settings
from django.db import models
from django.utils import timezone
import uuid

class Course(models.Model):
    title=models.CharField(max_length=180)
    slug=models.SlugField(unique=True)
    summary=models.TextField()
    description=models.TextField(blank=True)
    level=models.CharField(max_length=40,default="Beginner")
    order=models.PositiveIntegerField(unique=True)
    estimated_minutes=models.PositiveIntegerField(default=60)
    is_published=models.BooleanField(default=True)
    class Meta: ordering=["order"]
    def __str__(self): return self.title

class Lesson(models.Model):
    course=models.ForeignKey(Course,related_name="lessons",on_delete=models.CASCADE)
    title=models.CharField(max_length=180)
    slug=models.SlugField()
    order=models.PositiveIntegerField()
    introduction=models.TextField(blank=True)
    content=models.TextField(help_text="Separate paragraphs with a blank line.")
    key_takeaways=models.TextField(blank=True)
    is_published=models.BooleanField(default=True)
    class Meta:
        ordering=["order"]
        constraints=[models.UniqueConstraint(fields=["course","slug"],name="unique_lesson_slug_per_course")]
    def __str__(self): return f"{self.course.title}: {self.title}"

class Question(models.Model):
    lesson=models.ForeignKey(Lesson,related_name="questions",null=True,blank=True,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,related_name="assessment_questions",null=True,blank=True,on_delete=models.CASCADE)
    prompt=models.CharField(max_length=500)
    option_a=models.CharField(max_length=250)
    option_b=models.CharField(max_length=250)
    option_c=models.CharField(max_length=250)
    option_d=models.CharField(max_length=250)
    correct_answer=models.CharField(max_length=1,choices=[(x,x) for x in "ABCD"])
    explanation=models.TextField(blank=True)
    def __str__(self): return self.prompt[:80]

class Enrollment(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,related_name="enrollments",on_delete=models.CASCADE)
    course=models.ForeignKey(Course,related_name="enrollments",on_delete=models.CASCADE)
    enrolled_at=models.DateTimeField(default=timezone.now)
    completed_at=models.DateTimeField(null=True,blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["user","course"],name="unique_user_course_enrollment")]

class LessonProgress(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    lesson=models.ForeignKey(Lesson,on_delete=models.CASCADE)
    completed_at=models.DateTimeField(default=timezone.now)
    class Meta: constraints=[models.UniqueConstraint(fields=["user","lesson"],name="unique_user_lesson_progress")]

class AssessmentAttempt(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    score=models.PositiveIntegerField()
    total=models.PositiveIntegerField()
    passed=models.BooleanField(default=False)
    attempted_at=models.DateTimeField(default=timezone.now)

class Certificate(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    certificate_id=models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
    issued_at=models.DateTimeField(default=timezone.now)
    class Meta: constraints=[models.UniqueConstraint(fields=["user","course"],name="unique_course_certificate")]
