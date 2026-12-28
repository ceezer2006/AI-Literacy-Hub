from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Course, Lesson, Certificate, LessonProgress
from .views import course_unlocked, course_progress

User=get_user_model()

class LearningRulesTests(TestCase):
    def setUp(self):
        self.user=User.objects.create_user(username="learner",password="Strong-pass-123")
        self.first=Course.objects.create(title="First",slug="first",summary="First course",order=1)
        self.second=Course.objects.create(title="Second",slug="second",summary="Second course",order=2)
        self.lesson=Lesson.objects.create(course=self.first,title="Lesson",slug="lesson",order=1,content="Content")

    def test_first_course_is_unlocked(self):
        self.assertTrue(course_unlocked(self.user,self.first))

    def test_next_course_stays_locked_until_certificate_exists(self):
        self.assertFalse(course_unlocked(self.user,self.second))
        Certificate.objects.create(user=self.user,course=self.first)
        self.assertTrue(course_unlocked(self.user,self.second))

    def test_progress_is_zero_then_complete(self):
        self.assertEqual(course_progress(self.user,self.first),0)
        LessonProgress.objects.create(user=self.user,lesson=self.lesson)
        self.assertEqual(course_progress(self.user,self.first),100)
