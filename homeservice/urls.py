"""homeservice URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from Appservice import views

urlpatterns = [

    path('',views.home,name='home'),
    path('admin/', admin.site.urls),
    path('about',views.about,name='about'),
    path('pic',views.showpic,name='pic'),
    path('photo/<str:pk>',views.photofunction,name='photo'),
    path('upload',views.uploadfunction,name='upload'),
    path('contact',views.contact_view, name='contact'),
    path('booking',views.bookingpage,name='booking'),
    path('feedback',views.feedback_review_view, name='feedback'),
    path('page',views.page,name='page'),
    path('log',views.loginfun,name='log'),
    path('sign',views.registerfunction,name='sign'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/',views.profile_view, name='profile'),
    path('password',views.change_password,name='password'),
    path('editprofile/',views.edit_profile,name='editprofile'),
    path('payment/', views.payment_view, name='payment'),
    path('process_payment/', views.process_payment, name='process_payment'),
    path('payment_success/', views.payment_success, name='payment_success'),
    path('workerreg/',views.worker_register,name='workerreg'),
    path('worker_login/', views.worker_login, name='worker_login'),
    path('dashboard/',views.worker_dashboard,name='dashboard'),
    path('view_worker_profile/', views.view_worker_profile, name='view_worker_profile'),
    path('edit_worker_profile/', views.edit_worker_profile, name='edit_worker_profile'),
    path('change_worker_password/', views.change_worker_password, name='change_worker_password'),
    path('worker_logout/', views.worker_logout, name='worker_logout'),
    path('view_booking/',views.booking_list,name='view_booking'),
    path('admin_register/', views.admin_register, name='admin_register'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('manage_users/', views.manage_users, name='manage_users'),
    path('edit_user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('admin/delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('show_feedback/', views.show_feedback, name='show_feedback'),
    path('show_contact-messages/', views.show_contact_messages, name='show_contact_messages'),
    path('manage_workers/', views.manage_workers, name='manage_workers'),
    # path('workers_edit/<int:worker_id>/', views.edit_worker, name='edit_worker'),
    # path('workers_delete/<int:worker_id>/', views.delete_worker, name='delete_worker'),
]



    # path('demo', views.demo, name='demo'),



if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)