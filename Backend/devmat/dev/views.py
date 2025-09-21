from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.contrib.auth import authenticate

@csrf_exempt
def login_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            email = data.get("email")
            password = data.get("password")

            user = authenticate(username=email, password=password)
            if user is not None:
                return JsonResponse({"success": True, "message": "Login successful"})
            else:
                return JsonResponse({"success": False, "message": "Invalid credentials"})
        except Exception as e:
            return JsonResponse({"success": False, "message": str(e)})

    return JsonResponse({"success": False, "message": "Only POST method allowed"})

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
from .models import CustomUser  # your custom user model
from django.contrib.auth.hashers import make_password

@csrf_exempt  # only for testing; in production, handle CSRF properly
def api_register(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            # Extract fields
            first_name = data.get("firstName")
            last_name = data.get("lastName")
            email = data.get("email")
            password = data.get("password")
            age = data.get("age")
            gender = data.get("gender")
            location = data.get("location")
            languages = data.get("languages", [])
            frameworks = data.get("frameworks", [])
            preferences = data.get("preferences", [])

            # Basic validation
            if not all([first_name, last_name, email, password]):
                return JsonResponse({"error": "Missing required fields"}, status=400)

            # Check if email already exists
            if CustomUser.objects.filter(email=email).exists():
                return JsonResponse({"error": "Email already registered"}, status=400)

            # Create user
            user = CustomUser.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=make_password(password),
                age=age,
                gender=gender,
                location=location,
                # store JSON fields as text if you want
                languages=json.dumps(languages),
                frameworks=json.dumps(frameworks),
                preferences=json.dumps(preferences)
            )

            return JsonResponse({"success": True, "message": "User registered successfully!"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request method"}, status=405)
