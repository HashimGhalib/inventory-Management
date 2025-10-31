from django.contrib import admin
from django.urls import path
from .views import (Index, SignUpView, Dashboard, Profiles, ProfileEdit, ProfileDashboard,
                    AddItem, EditItem, DeleteItem, SoldOutItem,
                    DeleteSoldItem, AddSoldItem, EditSoldItem,
                    SaleView)
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', Index.as_view(), name='index'),
    path('profile/', Profiles.as_view(), name='profile'),
    path('profile/dashboard/<int:id>', ProfileDashboard.as_view(), name='profile-dashboard'),
    path('profile-edit/<int:pk>', ProfileEdit.as_view(), name='profile-edit'),
    path('dashboard/', Dashboard.as_view(), name='dashboard'),

#INVENTORY ITEMS

    path('add-item/', AddItem.as_view(), name='add-item'),
    path('edit-item/<int:pk>', EditItem.as_view(), name='edit-item'),
    path('delete/<int:pk>', DeleteItem.as_view(), name='delete-item'),

# SOLD OUT

    path('sold-out/', SoldOutItem.as_view(), name='sold-out-items'),
    path('add-sold-item/', AddSoldItem.as_view(), name='add-sold-item'),
    path('edit-sold-item/<int:pk>', EditSoldItem.as_view(), name='edit-sold-item'),
    path('delete-sold-item/<int:pk>', DeleteSoldItem.as_view(), name='delete-sold-item'),

#SALES

    path('sale/', SaleView.as_view(), name='sale'),

    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='inventory/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='inventory/logout.html'), name='logout'),


]
