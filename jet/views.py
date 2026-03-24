from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
import json

def signup_page(request):
    if request.method == 'POST':
        try:
            if request.content_type == 'application/json':
                data = json.loads(request.body)
                username = data.get('username')
                password = data.get('password')
                email = data.get('email')
            else:
                username = request.POST.get('username')
                password = request.POST.get('password')
                email = request.POST.get('email')

            if User.objects.filter(username=username).exists():
                if request.content_type == 'application/json':
                    return JsonResponse({'detail': 'Username already taken!'}, status=400)
                messages.error(request, "Username already taken!")
                return render(request, 'signup.html')

            user = User.objects.create_user(username=username, password=password, email=email)
            if request.content_type == 'application/json':
                return JsonResponse({'detail': 'Signup successful!'}, status=201)
            messages.success(request, "Signup successful! Please login.")
            return redirect('login_page')

        except Exception as e:
            if request.content_type == 'application/json':
                return JsonResponse({'detail': str(e)}, status=400)
            messages.error(request, f"Error: {e}")

    return render(request, 'signup.html')


def login_page(request):
    return render(request, 'login.html')
