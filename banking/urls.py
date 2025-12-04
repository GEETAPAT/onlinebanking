from django.urls import path
from django.views.generic import TemplateView
from . import views
from django.urls import path
from .views import predict_loan

urlpatterns = [
 
    path('', views.dashboard, name='home'),  # Root path redirects to dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    path('deposit/', views.deposit, name='deposit'),
    path('withdraw/', views.withdraw, name='withdraw'),
    path('tools/', views.tools_menu, name='tools_menu'),
    
    path("tools/emi/", views.emi_tool, name="emi_tool"),
    path("tools/sip/", views.sip_tool, name="sip_tool"),
    path("tools/fd/", views.fd_tool, name="fd_tool"),
    path("tools/rd/", views.rd_tool, name="rd_tool"),
    path("tools/retirement/", views.retirement_tool, name="retirement_tool"),
    path("tools/home_loan/", views.home_loan_tool, name="home_loan_tool"),
    path("tools/credit_card/", views.cc_tool, name="cc_tool"),
    path("tools/taxable_income/", views.tax_tool, name="tax_tool"),
    path("tools/budget/", views.budget_tool, name="budget_tool"),
    path("tools/net_worth/", views.networth_tool, name="networth_tool"),
    path("banking/templates/predict/", views.predict_loan, name="predict"),
]


