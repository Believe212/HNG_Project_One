import os
import django
from django.conf import settings
from django.http import JsonResponse, HttpResponse
from django.urls import path
import requests
from datetime import datetime

# -------------------------------
# Minimal Django Configuration
# -------------------------------
settings.configure(
    DEBUG=True,
    ROOT_URLCONF=__name__,
    SECRET_KEY='dummy',
    ALLOWED_HOSTS=['*'],
)

# -------------------------------
# Your profile and fallback data
# -------------------------------
USER_INFO = {
    "email": "believenosak@gmail.com",
    "name": "Believe Nosakhare",
    "stack": "Python/Django"
}

FALLBACK_FACT = "Cats are mysterious creatures."
FALLBACK_IMAGE = "https://cdn2.thecatapi.com/images/MTY3ODIyMQ.jpg"

# -------------------------------
# View functions
# -------------------------------
def home(request):
    """Home page with cat image and clickable link to /me."""
    try:
        image_response = requests.get("https://api.thecatapi.com/v1/images/search", timeout=5)
        image_response.raise_for_status()
        cat_image_url = image_response.json()[0].get("url", FALLBACK_IMAGE)
    except (requests.RequestException, IndexError, KeyError):
        cat_image_url = FALLBACK_IMAGE

    html = f"""
        <div style="text-align:center; font-family:Arial; margin-top:50px;">
            <h1> Welcome to the Cat Info App </h1>
            <p>Go to <code>/me</code> OR Click on "Click Here" below to see a random cat fact and my profile info.</p>
            <a href="/me/" 
               style="display:inline-block; padding:10px 20px; margin-top:20px;
                      background-color:#007bff; color:white; text-decoration:none;
                      border-radius:8px; font-weight:bold; box-shadow:0 2px 5px rgba(0,0,0,0.2);">
                Click Here🐱
            </a>
            <div style="margin-top:40px;">
                <img src="{cat_image_url}" alt="Cute Cat" 
                     style="width:400px; border-radius:15px; box-shadow:0 0 10px #999;">
            </div>
        </div>
    """
    return HttpResponse(html)


def me(request):
    """Return JSON data with cat fact and user info."""
    timestamp = datetime.utcnow().isoformat() + "Z"

    try:
        fact_response = requests.get("https://catfact.ninja/fact", timeout=5)
        fact_response.raise_for_status()
        cat_fact = fact_response.json().get("fact", FALLBACK_FACT)
    except requests.RequestException:
        cat_fact = FALLBACK_FACT


    data = {
        "status": "success",
        "user": USER_INFO,
        "timestamp": timestamp,
        "fact": cat_fact

    }

    return JsonResponse(data)


# -------------------------------
# URL patterns
# -------------------------------

urlpatterns = [
    path("", home),
    path("me/", me),    # <-- add trailing slash
    path("me", me),     # <-- keep this to allow /me without slash
]

# -------------------------------
# Run the Django app
# -------------------------------git init
# git add .
# git commit -m "Ready for Railway deployment"
# git branch -M main
# git remote add origin <your-github-repo-url>
# git push -u origin main
if __name__ == "__main__":
    from django.core.management import execute_from_command_line
    import sys
    import os
    import django

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", __name__)
    django.setup()

    port = int(os.environ.get("PORT", 8000))  # use Railway's PORT
    execute_from_command_line([sys.argv[0], "runserver", f"0.0.0.0:{port}"])
