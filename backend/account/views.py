from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from .models import Booking, Schedule, Users


def Register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


@login_required
def Profile(request):
    bookings = Booking.objects.filter(id_users=request.user.pk).exclude(status="cancelled")
    schedule_ids = bookings.values_list("id_schedule", flat=True)
    trainings = Schedule.objects.filter(id_schedule__in=schedule_ids).order_by("date", "start_time")

    trainer_ids = [training.trainer_id for training in trainings]
    trainers = Users.objects.filter(role="trainer").only("first_name", "last_name").in_bulk(trainer_ids)

    for training in trainings:
        training.trainer = trainers.get(training.trainer_id)

    return render(request, "profile.html", {
        "person": request.user,
        "trainings": trainings
    })
