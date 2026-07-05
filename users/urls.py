from django.urls import include, path
from . import views
urlpatterns = [
     path('',views.mainpage),
     path('get_user/<int:int_id>',views.get_user),
     path('post_user/',views.post_user),
     path('put_patch/<int:int_id>',views.put_patch),
     path('getall/',views.getall)
]
