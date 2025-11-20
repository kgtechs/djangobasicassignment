from django.shortcuts import render, HttpResponse


from academy.models import Course, Trainer, Student

# Create your views here.


def homepage(request):
    courses = Course.objects.all().count()
    trainers_count = Trainer.objects.all().count()
    students_count = Student.objects.all().count()

    context = {
        'course_count': courses,
        'trainers': trainers_count,
        'students': students_count
    }

    return render(request=request, template_name="academy\index.html", context=context)
