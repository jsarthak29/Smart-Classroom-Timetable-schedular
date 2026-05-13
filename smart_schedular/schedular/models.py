from django.db import models


class Department(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):

        return self.name




class Course(models.Model):

    name = models.CharField(max_length=100)

    department = models.ForeignKey(Department,on_delete=models.CASCADE)

    def __str__(self):

        return self.name




class Semester(models.Model):

    number = models.IntegerField()

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    def __str__(self):

        return f"{self.course} Sem {self.number}"




class Section(models.Model):

    name = models.CharField(max_length=10)

    semester = models.ForeignKey(Semester,on_delete=models.CASCADE)

    def __str__(self):

        return f"{self.semester} {self.name}"




class Subject(models.Model):

    name = models.CharField(max_length=100)

    semester = models.ForeignKey(Semester,on_delete=models.CASCADE)

    hours_per_week = models.IntegerField()

    def __str__(self):

        return self.name




class Faculty(models.Model):

    name = models.CharField(max_length=100)

    department = models.ForeignKey(Department,on_delete=models.CASCADE)

    def __str__(self):

        return self.name




class Classroom(models.Model):

    room_number = models.CharField(max_length=20)

    capacity = models.IntegerField()

    is_lab = models.BooleanField(default=False)

    def __str__(self):

        return self.room_number




class Shift(models.Model):

    start_time = models.TimeField()

    end_time = models.TimeField()

    def __str__(self):

        return f"{self.start_time}-{self.end_time}"




class Timetable(models.Model):

    subject = models.ForeignKey(Subject,on_delete=models.CASCADE)

    faculty = models.ForeignKey(Faculty,on_delete=models.CASCADE)

    classroom = models.ForeignKey(Classroom,on_delete=models.CASCADE)

    section = models.ForeignKey(Section,on_delete=models.CASCADE)

    shift = models.ForeignKey(Shift,on_delete=models.CASCADE)

    day = models.CharField(max_length=20)

    def __str__(self):

        return f"{self.section} {self.day}"