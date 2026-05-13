import random
from .models import Timetable, Section, Subject, Faculty, Classroom, Shift

days = ["Monday","Tuesday","Wednesday","Thursday","Friday"]


def is_slot_free(section, day, shift):

    return not Timetable.objects.filter(
        section=section,
        day=day,
        shift=shift
    ).exists()



def is_faculty_free(faculty, day, shift):

    return not Timetable.objects.filter(
        faculty=faculty,
        day=day,
        shift=shift
    ).exists()



def is_classroom_free(classroom, day, shift):

    return not Timetable.objects.filter(
        classroom=classroom,
        day=day,
        shift=shift
    ).exists()



def generate_timetable():

    Timetable.objects.all().delete()

    sections = Section.objects.all()

    shifts = list(Shift.objects.all())

    classrooms = list(Classroom.objects.all())



    for section in sections:

        subjects = Subject.objects.filter(
            semester=section.semester
        )

        faculty_list = Faculty.objects.filter(
            department=section.semester.course.department
        )

        for subject in subjects:

            for i in range(subject.hours_per_week):

                placed = False

                random.shuffle(days)

                random.shuffle(shifts)



                for day in days:

                    for shift in shifts:

                        if not faculty_list.exists():
                            continue

                        faculty = random.choice(list(faculty_list))

                        classroom = random.choice(classrooms)



                        if (

                            is_slot_free(section,day,shift)

                            and is_faculty_free(faculty,day,shift)

                            and is_classroom_free(classroom,day,shift)

                        ):



                            Timetable.objects.create(

                                subject=subject,

                                faculty=faculty,

                                classroom=classroom,

                                section=section,

                                shift=shift,

                                day=day

                            )



                            placed = True

                            break



                    if placed:

                        break