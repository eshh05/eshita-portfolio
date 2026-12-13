from django.shortcuts import get_object_or_404, render
from .models import Education, Experience, Project, Skill


def home(request):
    context = {
        "featured_projects": Project.objects.filter(featured=True)[:3],
        "project_count": Project.objects.count(),
        "experiences": Experience.objects.all()[:2],
    }
    return render(request, "portfolio/home.html", context)


def projects(request):
    return render(request, "portfolio/projects.html", {"projects": Project.objects.all()})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, "portfolio/project_detail.html", {"project": project})


def about(request):
    return render(request, "portfolio/about.html", {
        "experiences": Experience.objects.all(),
        "education_items": Education.objects.all(),
        "skills": Skill.objects.all(),
    })
