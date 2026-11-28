from django.urls import path
from .views import hello_view,contact_view
urlpatterns=[
  path('', hello_view, name='hello'),
  path('contacts/', contact_view),
]