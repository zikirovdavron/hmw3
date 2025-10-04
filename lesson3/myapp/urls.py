from django.urls import path
from .views import *

urlpatterns = [
    path('register/', RegisterAPIView.as_view()),
    path('login/', LoginAPIView.as_view()),
    path('profile/', ProfileAPIView.as_view()),
    path('courses/', CourseListView.as_view()),
    path('courses_create/', CreateCourseView.as_view()),
    path('student/', RetrieveStudentAPIView.as_view()),
    path('teacher/', ListTeacherApiVeiw.as_view()),
    path('admins/', ListAdminApiVeiw.as_view()),
    path('admins_update/<int:pk>', AdminUserUpdateAPIView.as_view()),
    path('admins_delete/<int:pk>', AdminUserDeleteAPIView.as_view()),
]