from django.shortcuts import render, HttpResponse


from .models import Course, Trainer, Student

# Create your views here.


# def homepage(request):
#     courses = Course.objects.all().count()
#     trainers_count = Trainer.objects.all().count()
#     students_count = Student.objects.all().count()

#     context = {
#         'course_count': courses,
#         'trainers': trainers_count,
#         'students': students_count
#     }

#     return render(request=request, template_name="academy\index.html", context=context)


def course_details(request):
    courses = Course.objects.all()

    context = {
        'courses': courses
    }

    return render(request=request, template_name="academy\course-details.html", context=context)



def trainer_details(request):
    trainers = Trainer.objects.all()

    context = {
        'trainers': trainers
    }

    return render(request=request, template_name="academy/trainer-details.html", context=context)



def student_details(request):
    students = Student.objects.prefetch_related()

    context = {
        'students': students
    }
    return render(request=request, template_name="academy/student-details.html", context=context)