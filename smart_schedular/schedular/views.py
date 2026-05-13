def timetable_view(request):
    generate_timetable()

    timetable = Timetable.objects.all()

    days = ["MON", "TUE", "WED", "THU", "FRI"]
    slots = ["1", "2", "3", "4", "5", "6", "7"]

    return render(request, "timetable.html", {
        "timetable": timetable,
        "days": days,
        "slots": slots
    })