from django.contrib import admin
from .models import Category, Test, Question, Choice
from .models import Result

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4

class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ('text', 'test', 'is_active')

class ResultAdmin(admin.ModelAdmin):
    list_display = ('test', 'correct', 'wrong', 'percent', 'created_at')
    list_filter = ('test',)


admin.site.register(Category)
admin.site.register(Test)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Result, ResultAdmin)