from rest_framework.routers import DefaultRouter
from taikhoan import views
from django.urls import path, include

router = DefaultRouter()

router.register('users', views.UserViewSet)
router.register('bacsi', views.BacSiViewSet)
router.register('chuyen-khoa', views.ChuyenKhoaViewSet)

urlpatterns = [
    path('', include(router.urls))
]