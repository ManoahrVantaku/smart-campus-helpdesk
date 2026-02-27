from django.contrib import admin
from django.urls import path
from ticketraiser.views import ticket_list, ticket_detail
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [

    path('admin/', admin.site.urls),

    
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),

    
    path('tickets/', ticket_list),
    path('tickets/<int:id>/', ticket_detail),
]
