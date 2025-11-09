from django.contrib import admin
from django.urls import path, include
from plants.views_auth import SignUpView 
from django.contrib.auth import views as auth_views  


urlpatterns = [
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('admin/', admin.site.urls),
    path('', include('plants.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout/password reset
    path('signup/', SignUpView.as_view(), name='signup'),
]
