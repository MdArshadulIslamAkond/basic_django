from django.urls import path,include
from . import views
urlpatterns = [
    # path('admin/', admin.site.urls),
    path('home/', views.home, name="home"),
    path('contact/', views.contact, name="contact"),
    path('register/', views.register, name="register")
]