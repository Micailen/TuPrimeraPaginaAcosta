
from django.urls import path
from django.contrib.auth.views import LoginView, PasswordChangeView, PasswordChangeDoneView
from cuentas.views import registro_usuario, profile_view, custom_logout

urlpatterns = [
    path('login/', LoginView.as_view(template_name='cuentas/login.html'), name='login'),
    path('register/', registro_usuario, name='register'),
    path('logout/', custom_logout, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('password_change/', PasswordChangeView.as_view(template_name='cuentas/password_change.html'), name='password_change'),
    path('password_change/done/', PasswordChangeDoneView.as_view(template_name='cuentas/password_change_done.html'), name='password_change_done'),
]