from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from main.views.users import CurrentUserView, RegisterView
from main.views.tasks import TaskCreateView


urlpatterns = [
    # AUTH
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),   # login
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # TASKS
    path('tasks/create/', TaskCreateView.as_view(), name='task-create'),
    
    # USER
    path('user/current_user/', CurrentUserView.as_view(), name='current-user'),
]