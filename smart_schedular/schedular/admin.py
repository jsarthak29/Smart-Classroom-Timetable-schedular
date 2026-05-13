from django.contrib import admin
from .models import Department, Course, Semester, Section, Subject, Faculty, Classroom, Shift, Timetable


admin.site.register(Department)
admin.site.register(Course)
admin.site.register(Semester)
admin.site.register(Section)

admin.site.register(Subject)
admin.site.register(Faculty)
admin.site.register(Classroom)
admin.site.register(Shift)
admin.site.register(Timetable)