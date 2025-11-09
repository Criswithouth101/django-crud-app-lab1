from django.contrib import admin
from django.urls import path, include
from plants.views_auth import SignUpView   

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('plants.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout/password reset
    path('signup/', SignUpView.as_view(), name='signup'),
]

