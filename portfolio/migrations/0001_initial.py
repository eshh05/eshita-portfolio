from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Education",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("institution", models.CharField(max_length=160)),
                ("qualification", models.CharField(max_length=160)),
                ("period", models.CharField(blank=True, max_length=80)),
                ("detail", models.CharField(blank=True, max_length=240)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "-id"], "verbose_name_plural": "education"},
        ),
        migrations.CreateModel(
            name="Experience",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("role", models.CharField(max_length=120)),
                ("organization", models.CharField(max_length=120)),
                ("period", models.CharField(blank=True, max_length=80)),
                ("description", models.TextField()),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "-id"], "verbose_name_plural": "experience"},
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("slug", models.SlugField(blank=True, unique=True)),
                ("eyebrow", models.CharField(blank=True, help_text="Short label, e.g. AI • BACKEND", max_length=80)),
                ("summary", models.CharField(max_length=240)),
                ("description", models.TextField(blank=True, help_text="Longer project overview. Plain text is fine.")),
                ("tech_stack", models.CharField(help_text="Comma-separated technologies", max_length=240)),
                ("github_url", models.URLField(blank=True)),
                ("live_url", models.URLField(blank=True)),
                ("featured", models.BooleanField(default=False)),
                ("sort_order", models.PositiveIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["sort_order", "title"]},
        ),
        migrations.CreateModel(
            name="Skill",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80)),
                ("category", models.CharField(choices=[("languages", "Languages"), ("backend", "Backend & databases"), ("ai", "AI & data"), ("tools", "Tools")], default="tools", max_length=20)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["category", "sort_order", "name"]},
        ),
    ]
