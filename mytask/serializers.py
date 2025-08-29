from mytask.models import Task, Tag, Category, Note
from rest_framework import serializers

class TaskSerializer (serializers.ModelSerializer) :    
    class Meta:
        model = Task  # Make sure to import Task from your models
        fields = ['id', 'name','due_date','category','tag']
        
class TagSerializer (serializers.ModelSerializer) :
    tasks_count = serializers.IntegerField(read_only=True)
    
    status = serializers.SerializerMethodField()
    def get_status(self, obj_Tag):
        if getattr(obj_Tag, 'tasks_count', 0) > 3:
            return 'To Many'
        elif getattr(obj_Tag, 'tasks_count', 0) <= 3:
            return 'A Few'
        else:
            return 'None'
    class Meta:
        model = Tag
        fields = ['id', 'label','tasks_count','status']

    
class CategorySerializer (serializers.ModelSerializer) :
    tasks_count = serializers.IntegerField(read_only=True)
    
    status = serializers.SerializerMethodField()
    def get_status(self, obj_Category):
        if getattr(obj_Category, 'tasks_count', 0) > 3:
            return 'To Many'
        elif getattr(obj_Category, 'tasks_count', 0) <= 3:
            return 'A Few'
        else:
            return 'None'
  
    class Meta:
        model = Category  # Make sure to import Category from your models
        fields = ['id', 'name','hex_color','tasks_count','status']
        
class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note  # Make sure to import Note from your models
        fields = ['id', 'content']