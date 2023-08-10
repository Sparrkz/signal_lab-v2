from django.urls import path
from . import views


urlpatterns = [ 
    path('', views.dashboard, name="dashboard"),
    path('profile_settings/', views.profile_settings, name="profile_settings"),
    path('deposit/', views.deposit, name="deposit"),
    path('deposit_history/', views.deposit_history, name="deposit_history"),
    # path('referrals/', views.referrals, name="referrals"),
    # path('signals/', views.signals, name="signals"),
    # path('tickets/', views.tickets, name="tickets"),
    path('transactions/', views.transactions, name="transactions")


]