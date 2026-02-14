from django.urls import path
from . import views

urlpatterns = [
    # First interface: sender writes message
    path("", views.send_message, name="send_message"),

    # Second interface: receiver views message and can reply
    path("card/<int:message_id>/", views.view_message, name="view_message"),
]
