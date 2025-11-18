from django.shortcuts import render
from .models import Tour
from .models import place
# Create your views here.
def main(request):
    qs = Tour.objects.all()
    filters = {}
    title = request.GET.get("city")
    start = request.GET.get("chek-in")
    ending  = request.GET.get("chek-out")
    adult = request.GET.get("adult")
    child = request.GET.get("children")
    room = request.GET.get("room")
    if title:
        filters["title__icontains"]=title
    
    if start:
        filters["start__gte"] = start
    if ending:
        filters["ending__gte"] = ending
    if adult:
        filters["adult__gte"] = adult
    if child:
        filters["child__gte"] = child
    if room:
        filters["room__gte"] = room
    qs = qs.filter(**filters)
    context = {
        "tours":qs,
        "plase":place.objects.all()
    }
    return render(request,"index.html",context=context)
