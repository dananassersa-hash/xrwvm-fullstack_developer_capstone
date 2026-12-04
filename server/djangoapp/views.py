from django.http import JsonResponse
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect
from .models import CarMake, CarModel
import logging
import json
import requests

logger = logging.getLogger(__name__)


@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']

    user = authenticate(username=username, password=password)

    data = {"userName": username}

    if user is not None:
        login(request, user)
        data = {
            "userName": username,
            "status": "Authenticated"
        }

    return JsonResponse(data)


@csrf_exempt
def logout_request(request):
    logout(request)
    return JsonResponse({"status": "Logged out"})


def get_cars(request):
    cars = []

    for car in CarModel.objects.all():
        cars.append({
            "CarMake": car.car_make.name,
            "CarModel": car.name,
            "CarType": car.type,
            "CarYear": car.year
        })

    return JsonResponse({"CarModels": cars})


def dealers_page(request):
    response = requests.get(
        'http://localhost:3030/fetchDealers',
        timeout=10
    )

    dealers = response.json()

    return render(request, 'Dealers.html', {
        'dealers': dealers
    })


def login_page(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/dealers')

        error = "Invalid username or password"

    return render(request, 'Login.html', {
        'error': error
    })


def logout_page(request):
    logout(request)
    return redirect('/dealers')
def dealer_details(request, dealer_id):
    dealer_response = requests.get(
        f'http://localhost:3030/fetchDealer/{dealer_id}',
        timeout=10
    )

    reviews_response = requests.get(
        f'http://localhost:3030/fetchReviews/dealer/{dealer_id}',
        timeout=10
    )

    dealers = dealer_response.json()
    reviews = reviews_response.json()

    if not dealers:
        return redirect('/dealers')

    return render(request, 'DealerDetails.html', {
        'dealer': dealers[0],
        'reviews': reviews
    })
def post_review(request, dealer_id):
    if not request.user.is_authenticated:
        return redirect('/login')

    if request.method == 'POST':
        car = CarModel.objects.get(
            id=request.POST.get('car')
        )

        data = {
            "name": request.user.username,
            "dealership": dealer_id,
            "review": request.POST.get('review'),
            "purchase": request.POST.get('purchase') == 'yes',
            "purchase_date": request.POST.get('purchase_date'),
            "car_make": car.car_make.name,
            "car_model": car.name,
            "car_year": car.year
        }

        response = requests.post(
            'http://localhost:3030/insert_review',
            json=data,
            timeout=10
        )

        response.raise_for_status()

        return redirect(f'/dealer/{dealer_id}')

    return render(request, 'PostReview.html', {
        'dealer_id': dealer_id,
        'cars': CarModel.objects.all()
    })
