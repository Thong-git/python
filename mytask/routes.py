from django.urls import path

from mytask import admin
from . import views
from rest_framework_nested.routers import DefaultRouter,NestedDefaultRouter
from .views import TaskViewSet, CategoryViewSet,TagViewSet,NoteViewSet

router = DefaultRouter()
router.register('tasks', TaskViewSet)
sub_note=NestedDefaultRouter(router, 'tasks', lookup='task')
sub_note.register('notes', NoteViewSet, basename='task-notes')


router.register('categories', CategoryViewSet)
router.register('tags', TagViewSet)

# Api routes version3
urlpatterns = router.urls + sub_note.urls

# urlpatterns = [
#     # web pages routes
#     # path('homepage/', views.home, name='homepage'),
#     # path('contact/', views.contact, name='contact'),
#     # path('about/', views.about, name='about'),
    
#     # Api routes version2
#     # path('', views.TaskView.as_view()),
#     # path('<id>/', views.TaskDetails.as_view()),
# ] 