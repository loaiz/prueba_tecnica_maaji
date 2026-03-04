from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from core.views import TaskStatusView, MonitorView, TaskMonitorAPIView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('inventory.urls')),
    path('api/tasks/monitor/', TaskMonitorAPIView.as_view(), name='task-monitor'),
    path('api/tasks/<str:task_id>/', TaskStatusView.as_view(), name='task-status'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('monitor/', MonitorView.as_view(), name='monitor'),
]