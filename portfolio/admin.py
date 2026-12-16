from django.contrib import admin
from .models import Education, Experience, Highlight, Project, Skill

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "sort_order")
    list_filter = ("featured",)
    search_fields = ("title", "summary", "tech_stack")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "period", "sort_order")

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("institution", "qualification", "period", "sort_order")

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "sort_order")
    list_filter = ("category",)

@admin.register(Highlight)
class HighlightAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "period", "sort_order")
    list_filter = ("category",)
