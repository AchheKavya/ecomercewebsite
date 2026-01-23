from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.mail import send_mail
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from store.models import Category 
from django.shortcuts import render
from .models import Banner
from django.contrib.auth import logout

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
        username_input = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

      
        if User.objects.filter(email=email).exists():
            return render(request, 'signup.html', {
                'error': 'Email already registered'
            })

        
        base_username = username_input.lower().replace(" ", "")
        username = base_username
        counter = 1

        while User.objects.filter(username=username).exists():
            username = f"{base_username}_{counter}"
            counter += 1

    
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

# class LoginView(View):
#     def get(self, request):
#         return render(request, 'login.html')

#     def post(self, request):
#         logout(request)

#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(
#             request,
#             username=username,
#             password=password
#         )

#         if user is not None and user.is_active:
#             login(request, user)
#             return redirect('dashboard')

#         return render(request, 'login.html', {
#             'error': 'Invalid username or password'
#         })
class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
      
        cart = request.session.get('cart')

        logout(request)

        
        if cart:
            request.session['cart'] = cart

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user and user.is_active:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid username or password'
        })


from django.contrib.auth import logout
class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')

class DashboardView(LoginRequiredMixin, View):
    def get(self, request):
        categories = Category.objects.all()
        return render(
            request,
            'dashboard.html',
            {'categories': categories}
        )
