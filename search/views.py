import requests

from urllib.parse import urlencode
from django.urls import reverse

from datetime import datetime
from django.shortcuts import render, redirect
from .models import Favorites

from .forms import FavoritesForm
from django.http import JsonResponse

# Create your views here.
def format_time(time):
    hours = int(time[0:2]) #hour mark, first section 0 to 1 index
    minutes = time[3:5] #minutes mark, from pos 3 to 4
    period = "AM"

    if hours >= 12:
        period = "PM"

    if hours > 12:
        hours -= 12

    elif hours == 0:
        hours = 12

    return str(hours) + ":" + minutes + " " + period

def search_page(request):
    events = []
    error = ""

    genre = request.GET.get("genre", "")
    city = request.GET.get("city", "")

    if request.GET.get("search"):
        if not genre and not city:
            error = "Enter a genre and city"
        elif not genre:
            error = "Enter a genre"
        elif not city:
            error = "Enter a city"

        else:
            url = "https://app.ticketmaster.com/discovery/v2/events.json"
            params = {
                "apikey": "zTKpeM5s8utxgTdp8uYUtBJTaDEUEsMf",
                "classificationName": genre,
                "city": city,
                "sort": "date,asc"
            }

            try:
                response = requests.get(url, params = params)
                response.raise_for_status() #Raise an exception for 4xx and 5xx status codes

                data = response.json()

                events = data.get('_embedded', {}).get('events', [])

                for event in events:
                    event["event_name"] = event.get("name", "N/A")

                    image_url = ""
                    if event.get("images"):
                        best_img = event["images"][0]
                        for curr_img in event["images"][1:]:
                            if curr_img.get("width", 0) * curr_img.get("height", 0) > best_img.get("width", 0) * best_img.get("height", 0):
                                best_img = curr_img
                            image_url = best_img.get("url", "")
                        event["image_url"] = image_url

                        start_date = event.get("dates", {}).get("start", {})

                        date = start_date.get("localDate", "")

                        if date != "":
                            date_object = datetime.strptime(date, "%Y-%m-%d")
                            date = date_object.strftime("%a %b %d %Y")

                        event["date"] = date

                        raw_time = start_date.get("localTime", "")

                        if raw_time != "":
                            event["time"] = format_time(raw_time)
                        else:
                            event["time"] = "N/A"

                        venues = event.get("_embedded", {}).get("venues", [])
                        venue = venues[0] if venues is not None and len(venues) > 0 else {}

                        event["venue_name"] = venue.get("name", "N/A")
                        event["address"] = venue.get("address", {}).get("line1", "")
                        event["venue_city"] = venue.get("city", {}).get("name", "")
                        event["state"] = venue.get("state", {}).get("stateCode", "")
                        event["ticket_url"] = event.get("url", "")

            except requests.exceptions.RequestException as e:
                error = "Could not get events"

    context = {
        "events": events,
        "genre": genre,
        "city": city,
        "error": error,
    }
    return render(request, 'search/search.html', context)

def add_favorite(request, event_id):
    if request.method == "POST":

        is_favorite = Favorites.objects.filter(event_id=event_id).exists()

        if is_favorite == False:
            Favorites.objects.create(
                event_id=event_id,
                event_name=request.POST.get("event_name", ""),
                venue_name=request.POST.get("venue_name", ""),
                event_date=request.POST.get("event_date", ""),
                event_url=request.POST.get("event_url", "")
        )

            message = "Event added"

        else:
            message = "Already in favorites"

        return JsonResponse(
        {
            'success': True,
            'created': not is_favorite,
            'message': message,
        })
    return JsonResponse({
            'success': False,
            'message': 'Invalid request'
        }, status=405)
def favorites_list(request):
    favorites = Favorites.objects.all()

    context = {'favorites': favorites}

    return render(request, 'search/favorites.html', context)

def edit_favorite(request, favorite_id):
    favorite = Favorites.objects.get(id=favorite_id)

    form = FavoritesForm(request.POST or None, instance=favorite)
    if form.is_valid():
        form.save()
        return redirect('favorites_list')

    return render(request, 'search/edit_favorite.html', {'form': form, 'favorite': favorite})

def delete_favorite(request, favorite_id):
    favorite = Favorites.objects.get(id=favorite_id)

    if request.method == "POST":
        favorite.delete()
        return redirect('favorites_list')

    return render(request, 'search/delete_favorite.html', {'favorite':favorite})