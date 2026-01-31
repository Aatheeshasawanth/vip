from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('add-player/', views.add_player, name='add_player'),
    path('settings/', views.update_settings, name='settings'),
    path('logout/', views.logout_view, name='logout'),
    path('matches/', views.matches_list, name='matches'),
    path('matches/start/', views.start_match, name='start_match'),
    path('matches/<int:match_id>/', views.scoreboard, name='scoreboard'),
    path('parent/<int:parent_id>/', views.parent_dashboard, name='parent_dashboard'),
    path('drills/', views.drills_list, name='drills'),
    path('drills/<int:drill_id>/', views.drill_detail, name='drill_detail'),
    path('playlists/', views.playlists_list, name='playlists'),
    path('playlists/create/', views.create_playlist, name='create_playlist'),
    path('playlists/<int:playlist_id>/', views.playlist_detail, name='playlist_detail'),
]
