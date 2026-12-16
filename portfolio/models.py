from django.db import models
from django.utils.text import slugify


def _lines(text):
    """Split a multi-line text field into clean, non-empty lines (strips leading bullets)."""
    return [line.strip().lstrip("•-– ").strip() for line in (text or "").splitlines() if line.strip()]


class Project(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    eyebrow = models.CharField(max_length=80, blank=True, help_text="Short label, e.g. AI • BACKEND")
    context_line = models.CharField(
        max_length=160, blank=True,
        help_text="Where/when it happened, e.g. 'Internship · JAK Technologies · May–Jul 2026'",
    )
    summary = models.CharField(max_length=240)
    description = models.TextField(blank=True, help_text="Short overview paragraph(s): the problem and why it mattered.")
    highlights = models.TextField(blank=True, help_text="What you built / personally did. One bullet per line.")
    outcome = models.CharField(max_length=200, blank=True, help_text="Result, ideally with a number. Shown on cards.")
    takeaway = models.TextField(blank=True, help_text="Optional: what you learned or would do next. Hidden when empty.")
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

    @property
    def highlight_list(self):
        return _lines(self.highlights)

    def __str__(self):
        return self.title


class Experience(models.Model):
    role = models.CharField(max_length=120)
    organization = models.CharField(max_length=120)
    period = models.CharField(max_length=80, blank=True)
    description = models.TextField(help_text="One bullet per line.")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-id"]
        verbose_name_plural = "experience"

    @property
    def bullets(self):
        return _lines(self.description)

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
        ("tools", "Frontend & tools"),
    ]
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="tools")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "sort_order", "name"]

    def __str__(self):
        return self.name


class Highlight(models.Model):
    """Scholarships, certifications and leadership roles shown on the About page."""

    CATEGORY_CHOICES = [
        ("recognition", "Recognition"),
        ("leadership", "Leadership"),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="recognition")
    title = models.CharField(max_length=160)
    detail = models.CharField(max_length=240, blank=True)
    period = models.CharField(max_length=40, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "sort_order", "id"]

    def __str__(self):
        return self.title
