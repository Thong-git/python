from django.contrib import admin
from .models import Task, Category, Tag, Profile
from datetime import datetime
from django.utils import timezone
# =============== Register your models here. =============== 
# admin.site.register(Category)
@admin.register(Category)
class CategoryModel(admin.ModelAdmin):
    list_display = ['id','name', 'hex_color','total_tasks']
    def total_tasks(self,obj_cateogory):
        return obj_cateogory.mytask.count()
    total_tasks.short_description='Tasks'
    

# admin.site.register(Tag)
@admin.register(Tag)
class TagModel(admin.ModelAdmin):
    list_display = ['id','label','total_tags']
    
    def total_tags(self,obj_tag):
        return obj_tag.mytask.count()
    total_tags.short_description='Tags'

# admin.site.register(profile)
@admin.register(Profile)
class ProfileModel(admin.ModelAdmin):
    list_display = ['user', 'phone','address', 'picture']

# admin.site.register(Task)
@admin.register(Task)
class TaskModel(admin.ModelAdmin):
    list_display = ['id','name', 'due_date','status','category','tag_list']
    # list_editable = ['category']
    search_fields=['name']
    def tag_list (self,obj_task):
        all_tags=obj_task.tag.all()
        tag_display=[]
        for item in all_tags:
            tag_display.append(item.label)
        return tag_display
    
    def status(self,obj_task):
        if obj_task.due_date < timezone.now().date():
            return "Late"
        else:
            return "On Going"