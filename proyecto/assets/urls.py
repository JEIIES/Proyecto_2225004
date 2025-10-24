from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('asset/<int:asset_id>/', views.asset_detail, name='asset_detail'),
    path('new/', views.new_asset, name='new_asset'),
    path('games/', views.game_list, name='game_list'),
    path('games/<int:game_id>/', views.game_detail, name='game_detail'),
    path('asset/download/<int:asset_id>/', views.download_asset, name='download_asset'),
]