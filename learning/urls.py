from django.urls import path
from . import views
urlpatterns=[
 path("",views.home,name="home"),
 path("accounts/register/",views.register,name="register"),
 path("accounts/login/",views.login_view,name="login"),
 path("accounts/logout/",views.logout_view,name="logout"),
 path("dashboard/",views.dashboard,name="dashboard"),
 path("courses/<slug:slug>/",views.course_detail,name="course_detail"),
 path("courses/<slug:course_slug>/<slug:lesson_slug>/",views.lesson_detail,name="lesson_detail"),
 path("courses/<slug:slug>/assessment/",views.assessment,name="assessment"),
 path("certificates/<uuid:certificate_id>/",views.certificate_detail,name="certificate_detail"),
]
