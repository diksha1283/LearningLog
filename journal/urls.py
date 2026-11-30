from django.urls import path
from . import views

app_name = 'journal'

urlpatterns = [

    # DASHBOARD
    path('', views.dashboard, name='dashboard'),

    # REGISTER AND LOGIN
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # PROFILE
    path('profile/', views.profile, name='profile'),

    # TOPICS
    path('topic/add/', views.topic_add, name='topic_add'),
    path('topic/<int:id>/', views.topic_detail, name='topic_detail'),
    path('topic/<int:id>/edit/', views.topic_edit, name='topic_edit'),
    path('topic/<int:id>/delete/', views.topic_delete, name='topic_delete'),

    # ENTRIES
    path('topic/<int:id>/entry/add/', views.entry_add, name='entry_add'),
    path('entry/<int:id>/edit/', views.entry_edit, name='entry_edit'),
    path('entry/<int:id>/delete/', views.entry_delete, name='entry_delete'),

]