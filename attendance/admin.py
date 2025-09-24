from django.contrib import admin
from .models import Person, Evaluation

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name','affiliation','role','day','email','created_at')
    search_fields = ('first_name','last_name','affiliation')

@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ('evaluator','created_at','avg_score')
    readonly_fields = ('avg_score',)
