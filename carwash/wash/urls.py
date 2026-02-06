from django.urls import path
from .views import login_view, employee, admin_dashboard, logout_view

urlpatterns = [
    path("", login_view, name="login"),
    path("employee/", employee, name="employee"),
    path("admin-dashboard/", admin_dashboard, name="admin"),
    path("logout/", logout_view, name="logout"),
]