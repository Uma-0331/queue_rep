
from django.urls import path,include
from.import views

urlpatterns = [
       path('qms-list/',views.Display, name='qms-list'),
]