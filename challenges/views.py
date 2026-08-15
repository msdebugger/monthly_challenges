from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse

monthly_Challenges = {
    "january" : "Eat no meat for the entire month",
    "february" : "Walk for at least 20 minutes everyday!",
    "march" : "Learn Django for at least 20 minutes everyday!",
    "april" : "Eat no meat for the entire month",
    "may" : "Walk for at least 20 minutes everyday!",
    "june" : "Learn Django for at least 20 minutes everyday!",
    "july" : "Eat no meat for the entire month",
    "august" : "Walk for at least 20 minutes everyday!",
    "september" : "Learn Django for at least 20 minutes everyday!",
    "october" : "Eat no meat for the entire month",
    "november" : "Walk for at least 20 minutes everyday!",
    "december" : "Learn Django for at least 20 minutes everyday!"    
}


def index(request):
    list_items = ""
    months = list(monthly_Challenges .keys())

    for month in months:
        capitalized_month = month.capitalize()
        month_path = reverse("month-challenge", args=[month])
        list_items += f"<li><a href=\"{month_path}\">{capitalized_month}</a></li>"

    response_data = f"<ul>{list_items}</ul>"
    return HttpResponse(response_data)





# Create your views here.
def monthly_challenge_by_number(request, month):
    months = list(monthly_Challenges.keys())
    if month > len(months):
        return HttpResponseNotFound("Invalid Request")
    
    redirect_month = months[month - 1]
    redirect_path = reverse("month-challenge", args=[redirect_month]) #challenges/january
    return HttpResponseRedirect(redirect_path)


def monthly_challenge(request, month):
    try:
        challenge_text = monthly_Challenges[month]
        return HttpResponse(challenge_text)
    except: 
        return HttpResponseNotFound("This month is not supported")    
    return HttpResponse(challenge_text)