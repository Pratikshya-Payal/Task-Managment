"""
URL configuration for todo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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


from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from todo import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('todo/', views.todo_view, name='todo'),
    path('add/', views.add_todo_view, name='add_todo'),
    path('edit/<int:srno>/', views.edit_todo_view, name='edit_todo'),
    path('delete/<int:srno>/', views.delete_todo_view, name='delete_todo'),
]

# static serving in dev
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])

