from django.urls import path
from django.http import HttpResponse
from . import views as vi

def home(request):
    return HttpResponse("Quantum Secure Email API is running 🚀")

urlpatterns = [
    path('', home),  # Visiting "/" shows a message
    path("get-public-key/", vi.getUserPublicKey),
    path("post-email/", vi.postEmail),
    path("register-user/", vi.registerUser),        # Make sure client uses trailing slash
    path("check-uniqueness/", vi.checkForUniqueness),
    path("get-inbox/", vi.returnInbox),
    path("clear-inbox/", vi.clearInbox),
]
