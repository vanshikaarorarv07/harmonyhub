
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from events.views import cover_page

urlpatterns = [
    path('', cover_page, name='cover_page'),
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='events/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='cover_page'), name='logout'),
    path('', include('events.urls')),
]
