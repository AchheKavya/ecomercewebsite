from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.mail import send_mail
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes


# from django.shortcuts import render

# def home(request):
#     return render(request, 'home.html')
# from django.views import View
# from django.shortcuts import render

# class SplashView(View):
#     def get(self, request):
#         return render(request, 'splash.html')

# from django.views import View
# from django.shortcuts import render
# from .models import Banner

# class SplashView(View):
#     def get(self, request):
#         banner = Banner.objects.filter(is_active=True).first()
#         return render(request, 'splash.html', {'banner': banner})



from django.shortcuts import render
from django.views import View
from .models import Banner

class SplashView(View):
    def get(self, request):
        banner = Banner.objects.filter(is_active=True).first()
        return render(request, 'splash.html', {'banner': banner})


def welcome(request):
    return render(request, 'welcome.html')


class SignupView(View):
    def get(self, request):
        return render(request, 'signup.html')

    def post(self, request):
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.is_active = False
        user.save()

        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)

        link = f"http://127.0.0.1:8000/verify/{uid}/{token}/"

        send_mail(
            'Verify your account',
            f'Click this link to verify your account:\n{link}',
            'yourgmail@gmail.com',
            [email],
        )

        return render(request, 'check_email.html')
class VerifyAccountView(View):
    def get(self, request, uidb64, token):
        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(pk=uid)
        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save()
            return redirect('login')

        return render(request, 'error.html')
from django.contrib.auth import logout

class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
       
        logout(request)

        email = request.POST.get('email')
        password = request.POST.get('password')

        users = User.objects.filter(email=email, is_active=True)

        for user_obj in users:
            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )
            if user:
                login(request, user)
                return redirect('dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid email or password'
        })
from django.contrib.auth import logout
class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')
# class DashboardView(LoginRequiredMixin, View):
#     def get(self, request):
#         return render(request, 'dashboard.html')
from django.views import View
from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from store.models import Category   # 🔥 IMPORT FROM STORE APP

class DashboardView(LoginRequiredMixin, View):
    def get(self, request):
        categories = Category.objects.all()
        return render(
            request,
            'dashboard.html',
            {'categories': categories}
        )
