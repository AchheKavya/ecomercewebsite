from django.urls import path
from .views import SignupView, VerifyAccountView, LoginView, DashboardView,LogoutView
from .views import SplashView,welcome
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', SplashView.as_view(), name='splash'), 
   
    path('welcome/', welcome, name='welcome'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('verify/<uidb64>/<token>/', VerifyAccountView.as_view(), name='verify'),
    path('login/', LoginView.as_view(), name='login'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('logout/', LogoutView.as_view(), name='logout'),
   


]
