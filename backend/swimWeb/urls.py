"""
URL configuration for swimWeb project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from django.contrib.auth.views import LoginView
from main import views
from account import views as account_views

urlpatterns = [
    path('', views.index, name='index'),
    path('index1.html', views.index),
    path('admin/', admin.site.urls),
    path('register/', account_views.Register, name='register'),
    path('login/', LoginView.as_view(template_name = 'login.html'), name ='login'),
    path('profile/', account_views.Profile, name='profile'),
]

for prefix, directory in settings.STATICFILES_DIRS:
    urlpatterns += static(f'/{prefix}/', document_root=directory)
