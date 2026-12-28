from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.shortcuts import get_object_or_404,redirect,render
from .models import Course,Lesson,Enrollment,LessonProgress,AssessmentAttempt,Certificate
PASS_MARK=70

def course_unlocked(user,course):
    if course.order==1: return True
    if not user.is_authenticated: return False
    previous=Course.objects.filter(order=course.order-1,is_published=True).first()
    return bool(previous and Certificate.objects.filter(user=user,course=previous).exists())

def course_progress(user,course):
    total=course.lessons.filter(is_published=True).count()
    done=LessonProgress.objects.filter(user=user,lesson__course=course).count() if user.is_authenticated else 0
    return round(done/total*100) if total else 0

def home(request):
    return render(request,"learning/home.html",{"courses":Course.objects.filter(is_published=True)})

def register(request):
    form=UserCreationForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        user=form.save(); login(request,user)
        first=Course.objects.filter(order=1,is_published=True).first()
        if first: Enrollment.objects.get_or_create(user=user,course=first)
        return redirect("dashboard")
    return render(request,"learning/auth.html",{"form":form,"heading":"Create your account","mode":"register"})

def login_view(request):
    form=AuthenticationForm(request,data=request.POST or None)
    if request.method=="POST" and form.is_valid():
        login(request,form.get_user()); return redirect("dashboard")
    return render(request,"learning/auth.html",{"form":form,"heading":"Welcome back","mode":"login"})

def logout_view(request):
    if request.method=="POST": logout(request)
    return redirect("home")

@login_required
def dashboard(request):
    rows=[]
    for course in Course.objects.filter(is_published=True):
        unlocked=course_unlocked(request.user,course)
        cert=Certificate.objects.filter(user=request.user,course=course).first()
        rows.append({"course":course,"unlocked":unlocked,"progress":course_progress(request.user,course),"certificate":cert})
        if unlocked and not cert: Enrollment.objects.get_or_create(user=request.user,course=course)
    return render(request,"learning/dashboard.html",{"rows":rows,"completed":Certificate.objects.filter(user=request.user).count()})

def course_detail(request,slug):
    course=get_object_or_404(Course,slug=slug,is_published=True)
    if not course_unlocked(request.user,course):
        messages.info(request,"Complete the previous course and earn its certificate to unlock this course.")
        return redirect("dashboard") if request.user.is_authenticated else redirect("register")
    if request.user.is_authenticated: Enrollment.objects.get_or_create(user=request.user,course=course)
    lessons=course.lessons.filter(is_published=True)
    completed=set(LessonProgress.objects.filter(user=request.user,lesson__course=course).values_list("lesson_id",flat=True)) if request.user.is_authenticated else set()
    cert=Certificate.objects.filter(user=request.user,course=course).first() if request.user.is_authenticated else None
    return render(request,"learning/course.html",{"course":course,"lessons":lessons,"completed_ids":completed,"progress":course_progress(request.user,course),"certificate":cert})

@login_required
def lesson_detail(request,course_slug,lesson_slug):
    course=get_object_or_404(Course,slug=course_slug,is_published=True)
    if not course_unlocked(request.user,course): return redirect("dashboard")
    lesson=get_object_or_404(Lesson,course=course,slug=lesson_slug,is_published=True)
    questions=lesson.questions.all(); feedback=None
    if request.method=="POST":
        if not questions:
            LessonProgress.objects.get_or_create(user=request.user,lesson=lesson)
            messages.success(request,"Lesson marked as complete.")
            return redirect("course_detail",slug=course.slug)
        correct=sum(1 for q in questions if request.POST.get(f"q{q.id}")==q.correct_answer)
        score=round(correct/questions.count()*100)
        if score>=60:
            LessonProgress.objects.get_or_create(user=request.user,lesson=lesson)
            feedback={"passed":True,"score":score,"message":"Good work. This lesson is now complete."}
        else: feedback={"passed":False,"score":score,"message":"Review the lesson and try again."}
    return render(request,"learning/lesson.html",{"course":course,"lesson":lesson,"questions":questions,"completed":LessonProgress.objects.filter(user=request.user,lesson=lesson).exists(),"feedback":feedback,"takeaways":[x for x in lesson.key_takeaways.splitlines() if x.strip()]})

@login_required
def assessment(request,slug):
    course=get_object_or_404(Course,slug=slug,is_published=True)
    if not course_unlocked(request.user,course): return redirect("dashboard")
    if course_progress(request.user,course)<100:
        messages.warning(request,"Complete every lesson before taking the final assessment.")
        return redirect("course_detail",slug=course.slug)
    questions=course.assessment_questions.all()
    if not questions:
        messages.info(request,"The final assessment for this course is being prepared.")
        return redirect("course_detail",slug=course.slug)
    result=None
    if request.method=="POST":
        correct=sum(1 for q in questions if request.POST.get(f"q{q.id}")==q.correct_answer)
        score=round(correct/questions.count()*100); passed=score>=PASS_MARK
        AssessmentAttempt.objects.create(user=request.user,course=course,score=score,total=questions.count(),passed=passed)
        result={"score":score,"passed":passed}
        if passed:
            cert,_=Certificate.objects.get_or_create(user=request.user,course=course)
            next_course=Course.objects.filter(order=course.order+1,is_published=True).first()
            if next_course: Enrollment.objects.get_or_create(user=request.user,course=next_course)
            result.update({"certificate":cert,"next_course":next_course})
    return render(request,"learning/assessment.html",{"course":course,"questions":questions,"result":result,"pass_mark":PASS_MARK})

@login_required
def certificate_detail(request,certificate_id):
    cert=get_object_or_404(Certificate,certificate_id=certificate_id,user=request.user)
    return render(request,"learning/certificate.html",{"certificate":cert})
