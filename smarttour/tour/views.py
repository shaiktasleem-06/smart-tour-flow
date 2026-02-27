from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .models import Attraction
from .forms import AttractionForm


def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


@login_required
def attraction_list(request):
    attractions = Attraction.objects.all()
    return render(request, 'attraction_list.html', {'attractions': attractions})


@login_required
def attraction_create(request):
    form = AttractionForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('attraction_list')
    return render(request, 'attraction_form.html', {'form': form})


@login_required
def attraction_update(request, pk):
    attraction = get_object_or_404(Attraction, pk=pk)
    form = AttractionForm(request.POST or None, instance=attraction)
    if form.is_valid():
        form.save()
        return redirect('attraction_list')
    return render(request, 'attraction_form.html', {'form': form})


@login_required
def attraction_delete(request, pk):
    attraction = get_object_or_404(Attraction, pk=pk)
    if request.method == "POST":
        attraction.delete()
        return redirect('attraction_list')
    return render(request, 'attraction_delete.html', {'attraction': attraction})


@login_required
def start(request):
    if request.method == "POST":
        time_available = int(request.POST.get("time"))
        category = request.POST.get("category")

        attractions = Attraction.objects.filter(category=category)

        selected = []
        total_time = 0

        for attraction in attractions:
            if total_time + attraction.visit_time <= time_available:
                selected.append(attraction)
                total_time += attraction.visit_time

        return render(request, "result.html", {
            "route": selected,
            "total": total_time
        })

    return render(request, "start.html")

@login_required
def virtual_tours(request):
    return render(request, "virtual_tours.html")

def logout_view(request):
    logout(request)
    return redirect('home')   # or redirect('/')
@login_required
def start(request):
    if request.method == "POST":
        time_available = request.POST.get("time_available")
        interests = request.POST.getlist("interests")
        pace = request.POST.get("pace")

        # Temporary debug logic
        print("Time:", time_available)
        print("Interests:", interests)
        print("Pace:", pace)

        return render(request, "tour_result.html", {
            "time": time_available,
            "interests": interests,
            "pace": pace
        })

    return render(request, "start.html")