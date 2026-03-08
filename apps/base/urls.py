from django.urls import path
from apps.base.views import *

urlpatterns = [

    path('public/settings/', PublicSettingsList.as_view()),
    path('public/settings/<slug:key>/', PublicSettingsDetail.as_view()),

    path('admin/settings/', AdminSettingsList.as_view()),
    path('admin/settings/<int:pk>/', AdminSettingsDetail.as_view()),

]