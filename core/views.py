from django.shortcuts import render
from django.views.generic.edit import CreateView
from allauth.account.views import SignupView
from .forms import CustomSignupForm
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

# Create your views here.
def home(request):
    return render(request, "index.html")


class HomeView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, **kwargs):
        return Response({
            "email": request.user.email
        })


class MySignupView(SignupView):
    form_class = CustomSignupForm
    success_url = '/accounts/login'
    template_name = 'registration/signup.html'
