"""
URL configuration for Employee_crm project.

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

from crm.views import CreateEmployeeView,EmployeeListView,EmployeeUpdateView,EmployeeDeleteView,EmployeeretrieveView,UserregisterView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('add_employee/', CreateEmployeeView.as_view()),
    path('list_employee/', EmployeeListView.as_view()),
    path('update/<int:pk>', EmployeeUpdateView.as_view()),
    path('delete/<int:pk>', EmployeeDeleteView.as_view()),
    path('retrieve/<int:pk>', EmployeeretrieveView.as_view()),
    path('register/', UserregisterView.as_view()),
]
