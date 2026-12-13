from django.db import models
from django.utils.text import slugify

class Project(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    eyebrow = models.CharField(max_length=80, blank=True, help_text="Short label, e.g. AI • BACKEND")
    summary = models.CharField(max_length=240)
    description = models.TextField(blank=True, help_text="Longer project overview. Plain text is fine.")
    tech_stack = models.CharField(max_length=240, help_text="Comma-separated technologies")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    @property
    def technologies(self):
        return [item.strip() for item in self.tech_stack.split(",") if item.strip()]

    def __str__(self):
        return self.title

class Experience(models.Model):
    role = models.CharField(max_length=120)
    organization = models.CharField(max_length=120)
    period = models.CharField(max_length=80, blank=True)
    description = models.TextField()
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-id"]
        verbose_name_plural = "experience"

    def __str__(self):
        return f"{self.role} — {self.organization}"

class Education(models.Model):
    institution = models.CharField(max_length=160)
    qualification = models.CharField(max_length=160)
    period = models.CharField(max_length=80, blank=True)
    detail = models.CharField(max_length=240, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-id"]
        verbose_name_plural = "education"

    def __str__(self):
        return f"{self.qualification} — {self.institution}"

class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("languages", "Languages"),
        ("backend", "Backend & databases"),
        ("ai", "AI & data"),
        ("tools", "Tools"),
    ]
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="tools")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "sort_order", "name"]

    def __str__(self):
        return self.name
