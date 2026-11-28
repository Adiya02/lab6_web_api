from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GroupViewSet, ChildViewSet, TeacherViewSet

router = DefaultRouter()
router.register(r'groups', GroupViewSet)
router.register(r'children', ChildViewSet)
router.register(r'teachers', TeacherViewSet)

urlpatterns = [
    path('', include(router.urls)),
]