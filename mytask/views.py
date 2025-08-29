from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Count
#api
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import TaskSerializer,CategorySerializer,TagSerializer,NoteSerializer
from .models import Task,Category,Tag,Note
# from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend

# ============================== Create your views here. ===================================

# def home(request):
#     return render(request, 'index.html')
#     # return HttpResponse("<h1>Hello, world!<h1>")

# def contact(request):
#     return render(request, 'contact.html')
# # Create your views here.

# def about(request):
#     return render(request, 'about.html')

# ============================== API Version3 ===================================
class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    
    def get_queryset(self):
        queryset = Task.objects.all()
        category_id = self.request.query_params.get('category')
        tag = self.request.query_params.get('tag')
        # if category_id is not None : 
        #     queryset = Task.objects.filter(category_id = category_id)
        # if tag is not None : 
        #     queryset = Task.objects.filter(tag = tag)
        # return queryset
        if category_id and tag:
            queryset = queryset.filter(category_id=category_id, tag=tag)
        elif category_id:
            queryset = queryset.filter(category_id=category_id)
        elif tag:
            queryset = queryset.filter(tag=tag)
        return queryset
        

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.annotate(
        tasks_count=Count('mytask')
    )
    serializer_class = CategorySerializer
    
class TagViewSet(ModelViewSet):
    queryset = Tag.objects.annotate(
        tasks_count=Count('mytask')
    )
    serializer_class = TagSerializer
    
class NoteViewSet(ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer
    
    def get_queryset(self):
        return Note.objects.filter(task_id=self.kwargs['task_pk'])
    
    def perform_create(self, serializer):
        task=Task.objects.get(pk=self.kwargs['task_pk'])
        serializer.save(task=task)

# ============================== API Version2 ===================================
# class TaskView(ListCreateAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
    
# class TaskDetails(RetrieveUpdateDestroyAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
#     lookup_field = 'id'


# ============================== API Version1 ===================================
# list and create views for Task model
# @api_view(['GET','POST'])
# def index(request):
#     if request.method == 'GET':
#         tasks = models.Task.objects.all()
#         serializer = serializers.TaskSerializer(tasks, many=True)
#         return Response(serializer.data)
#     elif request.method == 'POST':
#         client = serializers.TaskSerializer(data=request.data)
#         if client.is_valid():
#             client.save()
#             return Response(client.data, status=201)
#         return Response(client.errors, status=400)


# @api_view(['GET','PUT','PATCH','DELETE'])
# def task(request, id):
    # task = models.Task.objects.get(pk=id)
    # if request.method == 'GET':
    #     try:       
    #         # task = models.Task.objects.get(pk=id)   
    #         convert_data = serializers.TaskSerializer(task)
    #         return Response(convert_data.data)
    #     except models.Task.DoesNotExist:
    #         return Response({'error': 'Task not found'}, status=404)
    # elif request.method == 'PUT':
    #     client = serializers.TaskSerializer(task, data=request.data)
    #     if client.is_valid():
    #         client.save()
    #         return Response(client.data, status=200)
    #     return Response(client.errors, status=400)
    # elif request.method == 'PATCH':
    #     client = serializers.TaskSerializer(task, data=request.data, partial=True)
    #     if client.is_valid():
    #         client.save()
    #         return Response(client.data, status=200)
    #     return Response(client.errors, status=400)
    # elif request.method == 'DELETE':
    #     task.delete()
    #     return Response({'message': 'Task deleted successfully'}, status=204)