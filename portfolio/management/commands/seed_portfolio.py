from django.core.management.base import BaseCommand
from portfolio.models import Education, Experience, Project, Skill

class Command(BaseCommand):
    help = "Add starter portfolio content that you can edit in Django admin."

    def handle(self, *args, **options):
        projects = [
            {
                "title": "Natural Language to SQL Assistant",
                "slug": "nl-to-sql-assistant",
                "eyebrow": "AI · BACKEND · DATABASES",
                "summary": "An assistant that translates everyday questions into SQL queries for a relational database.",
                "description": "Project overview\nA natural-language interface for querying structured employee data.\n\nWhat to document\n• How the question is interpreted and converted into SQL.\n• How schema context is supplied to the model.\n• How queries are validated and executed safely.\n• How you evaluate correctness and handle failures.\n\nReplace this starter copy with details that accurately describe your implementation and results.",
                "tech_stack": "Python, SQL, Streamlit, LLM API",
                "featured": True,
                "sort_order": 1,
            },
            {
                "title": "HR Policy RAG Chatbot",
                "slug": "hr-policy-rag-chatbot",
                "eyebrow": "APPLIED AI · RAG",
                "summary": "A document question-answering assistant built around retrieval-augmented generation concepts.",
                "description": "Project overview\nA chatbot concept for answering questions from HR policy documents.\n\nWhat to document\n• Document loading and chunking.\n• Embeddings and retrieval configuration.\n• How source passages are presented with answers.\n• Evaluation examples, limitations, and failure cases.\n\nReplace this starter copy with details that accurately describe your implementation and results.",
                "tech_stack": "Python, RAG, Embeddings, Semantic Kernel / LangChain",
                "featured": True,
                "sort_order": 2,
            },
            {
                "title": "JobsifyAI MarketingAgent",
                "slug": "jobsifyai-marketing-agent",
                "eyebrow": "INTERNSHIP · FULL STACK",
                "summary": "Marketing campaign tooling involving a React frontend, FastAPI backend, and social-platform integrations.",
                "description": "Project overview\nWork connected to the MarketingAgent project during an internship.\n\nBefore publishing this page, confirm which code and screenshots you are permitted to share. Do not upload proprietary code, tokens, customer data, or internal documentation. Describe only the features you personally implemented.",
                "tech_stack": "React, TypeScript, FastAPI, PostgreSQL, Meta Graph API",
                "featured": True,
                "sort_order": 3,
            },
        ]
        for item in projects:
            slug = item.pop("slug")
            Project.objects.update_or_create(slug=slug, defaults=item)

        Experience.objects.get_or_create(
            role="Software Engineering Intern",
            organization="JAK Technologies",
            defaults={
                "period": "May 2026 – July 2026",
                "description": (
                    "Engineered VSME, an AI-powered marketing platform, using React, "
                    "FastAPI, PostgreSQL and Azure OpenAI. Built social publishing "
                    "pipelines with Meta Graph API and Cloudinary."
                ),
                "sort_order": 1,
            },
        )

        Experience.objects.get_or_create(
            role="AI and NLP Development Intern",
            organization="Hopefloats Technologies Pvt. Ltd.",
            defaults={
                "period": "May 2025 – July 2025",
                "description": (
                    "Developed NLP components using tokenization, embeddings and "
                    "transformer models. Built AI agent applications using Semantic "
                    "Kernel and Chainlit, with experience in NLP-based analytics "
                    "and data-processing workflows."
                ),
                "sort_order": 2,
            },
        )
                
        Education.objects.get_or_create(
            institution="Indian Institute of Technology Delhi",
            qualification="B.Tech in Biochemical Engineering & Biotechnology",
            defaults={
                "period": "2023 – Present",
                "detail": "CGPA: 6.94",
                "sort_order": 1,
            },
        )

        Education.objects.get_or_create(
            institution="The Vivekananda School, Delhi",
            qualification="Class XII | CBSE",
            defaults={
                "period": "2023",
                "detail": "Score: 92.4%",
                "sort_order": 2,
            },
        )

        Education.objects.get_or_create(
            institution="City Montessori School, Lucknow",
            qualification="Class X | ICSE",
            defaults={
                "period": "2021",
                "detail": "Score: 96.3%",
                "sort_order": 3,
            },
        )                

        starter_skills = [
            ("Python", "languages"), ("C++", "languages"), ("Java", "languages"), ("SQL", "languages"),
            ("FastAPI", "backend"), ("Django", "backend"), ("PostgreSQL", "backend"), ("REST APIs", "backend"),
            ("LLM applications", "ai"), ("RAG", "ai"), ("LangChain", "ai"), ("Semantic Kernel", "ai"),
            ("Git & GitHub", "tools"), ("Docker", "tools"), ("React", "tools"),
        ]
        for index, (name, category) in enumerate(starter_skills, start=1):
            Skill.objects.get_or_create(name=name, category=category, defaults={"sort_order": index})
        self.stdout.write(self.style.SUCCESS("Starter portfolio content added. Review and edit every entry in /admin/ before publishing."))
