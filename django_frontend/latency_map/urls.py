from django.contrib import admin
from django.urls import path
from dashboard import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/submit/', views.submit_ping, name='submit_ping'),
    path('', views.dashboard_view, name='dashboard'), # <-- NEW: Maps the home page to your dashboard
]