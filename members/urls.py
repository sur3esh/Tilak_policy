from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home-page'),
    path('policies/', views.policies, name='policies'),
    path('about-us/', views.about_us, name='about_us'),
    path('new-policies/', views.new_policies, name='new_policies'),
    path('premium-calculator/', views.premium_calculator, name='premium_calculator'),
    path('customer-service/', views.customer_service, name='customer_service'),
    path('branch-locator/', views.branch_locator, name='branch_locator'),
    path('career/', views.career, name='career'),
    path('opportunities/', views.opportunities, name='opportunities'),
    path('term-insurance/', views.term_insurance, name='term_insurance'),
    path('endowment-plans/', views.endowment_plans, name='endowment_plans'),
    path('pension-plans/', views.pension_plans, name='pension_plans'),
    path('health-plans/', views.health_plans, name='health_plans'),
    path('child-plans/', views.child_plans, name='child_plans'),
    path('search/', views.search_plans, name='search_plans'),
    path('search/status/', views.search_status, name='search_status'),
    path('policy/<int:pk>/', views.policy_detail, name='policy_detail'),
    path('gallery/', views.gallery, name='gallery'),
]