from django.core.management.base import BaseCommand

from portfolio.models import Education, Experience, Highlight, Project, Skill

# Every fact below comes from Eshita's CV (eshitacv.pdf). Edit this file (or use /admin/) to change
# the content. Re-running this command makes the database match this file: projects are updated in
# place (GitHub / live URLs you added in admin are kept), everything else is rebuilt.

PROJECTS = [
    {
        "slug": "vsme-ai-marketing-platform",
        "title": "VSME — AI Marketing Platform",
        "eyebrow": "FULL STACK · AI · PRODUCT",
        "context_line": "Internship · JAK Technologies · May – Jul 2026",
        "summary": "An AI-powered marketing platform for managing campaigns, drafts and automated social publishing.",
        "description": (
            "VSME is an AI-powered marketing platform I engineered during my internship at JAK Technologies. "
            "It takes marketing work from campaigns and drafts through to published social posts, built on a "
            "React front end, FastAPI services, a PostgreSQL data model for campaigns, drafts, posts and media "
            "assets, and Azure OpenAI for the AI features."
        ),
        "highlights": (
            "Engineered the platform end to end with React, FastAPI, PostgreSQL and Azure OpenAI\n"
            "Built social publishing pipelines with the Meta Graph API and Cloudinary for automated media workflows\n"
            "Developed REST APIs and database workflows for campaigns, drafts, posts, media assets and publishing operations\n"
            "Separately, optimised AI-driven hiring workflows for JobsifyAI, improving resume parsing and candidate matching"
        ),
        "outcome": "Automated pipeline from campaign draft to published social post",
        "tech_stack": "React, FastAPI, PostgreSQL, Azure OpenAI, Meta Graph API, Cloudinary",
        "featured": True,
        "sort_order": 1,
    },
    {
        "slug": "nl-to-sql-assistant",
        "title": "Natural Language to SQL Assistant",
        "eyebrow": "APPLIED AI · DATA",
        "context_line": "Internship project · Hopefloats Technologies · May – Jul 2025",
        "summary": "A Streamlit app that turns plain-English questions into SQL and explores the results visually.",
        "description": (
            "Querying a relational database normally means knowing SQL. This assistant lets you ask a question "
            "in plain English, generates the query with GPT-4-turbo, runs it against a multi-table PostgreSQL "
            "database and charts the answer."
        ),
        "highlights": (
            "Developed a Streamlit app that converts natural-language queries to SQL using OpenAI's GPT-4-turbo\n"
            "Connected it to a PostgreSQL backend for multi-table querying and real-time data exploration with Plotly and Matplotlib\n"
            "Evaluated NL-to-SQL performance across a diverse set of queries"
        ),
        "outcome": "80% query accuracy · 90% SQL execution success",
        "tech_stack": "Python, Streamlit, GPT-4-turbo, PostgreSQL, Plotly, Matplotlib",
        "featured": True,
        "sort_order": 2,
    },
    {
        "slug": "hr-policy-rag-chatbot",
        "title": "RAG Chatbot for HR Policy Q&A",
        "eyebrow": "APPLIED AI · RAG",
        "context_line": "Internship project · Hopefloats Technologies · May – Jul 2025",
        "summary": "A chatbot that answers HR policy questions using retrieval-augmented generation.",
        "description": (
            "This chatbot answers HR policy questions by retrieving the relevant policy passages and using them as "
            "context, so answers are drawn from the documents rather than from the model's memory."
        ),
        "highlights": (
            "Retrieved policies from a Chroma vector database and generated context-aware answers with GPT-4-turbo via LangChain\n"
            "Applied few-shot, role-based, chain-of-thought and constraint-based prompting to improve response quality"
        ),
        "outcome": "Answers grounded in retrieved policy text",
        "tech_stack": "Python, LangChain, Chroma, GPT-4-turbo, Prompt engineering",
        "featured": True,
        "sort_order": 3,
    },
    {
        "slug": "decyde-group-decision-app",
        "title": "Decyde: Group Decision App",
        "eyebrow": "PRODUCT DISCOVERY",
        "context_line": "Personal project · Dec 2026",
        "summary": "A discovery study and swipe-based prototype for how friend groups decide where to go.",
        "description": (
            "Friend groups lose time deciding on plans. Decyde is a discovery study (interview guide, survey and "
            "journey map) plus a prototype where each person swipes privately and the group sees a match percentage "
            "for every option.\n\n"
            "The survey and interview data in the repository are synthetic, created to practise the research and "
            "analysis method. They are not real user findings."
        ),
        "highlights": (
            "Designed the discovery study: interview guide, survey and journey map\n"
            "Built a swipe-based prototype in JavaScript that shows each option's group match percentage\n"
            "Wrote a Python script that summarises survey responses"
        ),
        "outcome": "Working prototype and analysis script (study data is synthetic)",
        "tech_stack": "JavaScript, Python, pandas",
        "github_url": "https://github.com/eshh05/decyde",
        "featured": True,
        "sort_order": 6,
    },
    {
        "slug": "funnel-retention-analysis",
        "title": "E-commerce Funnel and Retention Analysis",
        "eyebrow": "PRODUCT ANALYTICS",
        "context_line": "Personal project · Dec 2026",
        "summary": "Funnel and weekly cohort retention for an online store, built from 2.76M events.",
        "description": (
            "Analysis of the public Retailrocket e-commerce events dataset: 2.76M events from 1.41M visitors. "
            "The pipeline removes duplicates, groups activity into sessions (30 minutes of inactivity starts a new one), "
            "builds an ordered view, add-to-cart, purchase funnel and tracks weekly cohorts.\n\n"
            "The data shows where people leave, not why. The first cohort and the final week of data are partial, "
            "so they are read with caution."
        ),
        "highlights": (
            "Cleaned and validated 2.76M events, removing 460 duplicates\n"
            "Built 30-minute sessions and an ordered session funnel\n"
            "Built weekly cohort retention and charts with pandas and Matplotlib\n"
            "Proposed product-page, cart-reminder and first-week experiments from the findings"
        ),
        "outcome": "Biggest drop-off at view to cart (2.04%); 29% of carts convert to a purchase",
        "tech_stack": "Python, pandas, Matplotlib",
        "github_url": "https://github.com/eshh05/funnel-retention",
        "featured": True,
        "sort_order": 4,
    },
    {
        "slug": "checkout-ab-test",
        "title": "Checkout A/B Test",
        "eyebrow": "PRODUCT EXPERIMENTATION",
        "context_line": "Personal project · Dec 2026",
        "summary": "A demo checkout in two versions with random assignment and event logging, plus an experiment analysis.",
        "description": (
            "A demo shop that randomly gives each shopper a one-page or a three-step checkout and logs every step, "
            "paired with a script for sample size, significance, guardrail metrics and segments.\n\n"
            "The experiment data is simulated, with a mobile advantage built in, so the results show the method, "
            "not real user behaviour."
        ),
        "highlights": (
            "Built the demo checkout app with random assignment and step-level logging\n"
            "Calculated the sample size for a 2-point lift from a 30% baseline\n"
            "Ran a sample ratio check, guardrail metrics and device and traffic-source segments\n"
            "Recommended a mobile-first rollout and a separate desktop test"
        ),
        "outcome": "8,394 users per arm needed; mobile-first rollout recommended (simulated data)",
        "tech_stack": "Python, JavaScript, SciPy",
        "github_url": "https://github.com/eshh05/checkout-ab-test",
        "featured": True,
        "sort_order": 5,
    },
    {
        "slug": "rivers-and-stones-game-agent",
        "title": "Rivers and Stones Game Agent",
        "eyebrow": "ALGORITHMS · AI",
        "context_line": "Course project · Prof. Mausum · Oct 2025",
        "summary": "A game-playing agent that searches ahead with Minimax and alpha-beta pruning.",
        "description": (
            "An adversarial-search agent for the board game Rivers and Stones, built to pick strong moves "
            "within a fixed time budget."
        ),
        "highlights": (
            "Built a Minimax agent with alpha-beta pruning and depth-3 search for move selection at runtime\n"
            "Designed an evaluation function combining weighted scoring, positional heuristics, mobility and threat assessment\n"
            "Implemented time-bounded search with board-size adaptation, heuristic move ordering, opening logic and loop prevention"
        ),
        "outcome": "Time-bounded depth-3 adversarial search with heuristic move ordering",
        "tech_stack": "Minimax, Alpha-beta pruning, Heuristic search",
        "featured": False,
        "sort_order": 7,
    },
    {
        "slug": "flight-planner",
        "title": "Efficient Flight Planner",
        "eyebrow": "ALGORITHMS · GRAPHS",
        "context_line": "Course project · Prof. Srikanta Bedathur · Apr 2025",
        "summary": "Route-finding for dynamic itineraries that optimises by fare and number of hops.",
        "description": (
            "A flight planner that finds itineraries under real-world constraints such as layover times and "
            "per-city flight capacity."
        ),
        "highlights": (
            "Built custom route-finding algorithms using graphs, BFS and Dijkstra's algorithm to optimise flights by fare and hops\n"
            "Handled layover-time constraints, city flight capacity and scheduling through efficient data modelling and filtering\n"
            "Tailored search strategies to the constraints to reach the target runtimes"
        ),
        "outcome": "O(m) and O(m log m) runtimes",
        "tech_stack": "Graphs, BFS, Dijkstra, Data modelling",
        "featured": False,
        "sort_order": 8,
    },
    {
        "slug": "lru-cache-and-hash-library",
        "title": "LRU Cache & Hash-Indexed Library",
        "eyebrow": "DATA STRUCTURES · SYSTEMS",
        "context_line": "Course projects · Prof. Srikanta Bedathur, Prof. Vireshwar Kumar · Mar – Apr 2025",
        "summary": "Two data-structure builds: an O(1) LRU cache and a hash-indexed library search system.",
        "description": (
            "Two projects on making lookups fast: a cache that mimics OS-level eviction behaviour, and a "
            "library digitisation system that indexes every word of every book."
        ),
        "highlights": (
            "Designed a memory-efficient LRU cache with O(1) access, update and eviction using a hash map and a doubly linked list\n"
            "Built a modular library system with hash tables using chaining, linear probing and double hashing, with dynamic resizing\n"
            "Engineered dual indexing with merge sort and hashing for fast, ordered word retrieval across books"
        ),
        "outcome": "O(1) access, update and eviction in the cache",
        "tech_stack": "Hash tables, Doubly linked list, Merge sort, Hashing strategies",
        "featured": False,
        "sort_order": 9,
    },
]

EXPERIENCE = [
    {
        "role": "Software Engineering Intern",
        "organization": "JAK Technologies",
        "period": "May 2026 – Jul 2026",
        "description": (
            "Engineered VSME, an AI-powered marketing platform, using React, FastAPI, PostgreSQL and Azure OpenAI\n"
            "Built end-to-end social publishing pipelines with the Meta Graph API and Cloudinary\n"
            "Developed REST APIs and database workflows for campaigns, drafts, posts, media assets and publishing\n"
            "Optimised AI-driven hiring workflows for JobsifyAI, improving resume parsing and candidate matching"
        ),
        "sort_order": 1,
    },
    {
        "role": "AI/ML Intern",
        "organization": "Hopefloats Technologies Pvt. Ltd.",
        "period": "May 2025 – Jul 2025",
        "description": (
            "Built an NL-to-SQL assistant (80% accuracy, 90% execution success) and a RAG chatbot for HR policy Q&A\n"
            "Developed scalable NLP components for analytics and data-processing workflows with the R&D team\n"
            "Used tokenization, embeddings and transformer models for language-understanding tasks\n"
            "Built AI agents with Semantic Kernel and Chainlit; used Microsoft AI Foundry for experimentation and deployment testing"
        ),
        "sort_order": 2,
    },
]

EDUCATION = [
    {
        "institution": "Indian Institute of Technology Delhi",
        "qualification": "B.Tech, Biochemical Engineering & Biotechnology",
        "period": "2023 – Present",
        "detail": "Coursework: Data Structures & Algorithms, Intro to Computer Science, Linear Algebra, Process Dynamics & Control, Macroeconomics",
        "sort_order": 1,
    },
]

HIGHLIGHTS = [
    ("recognition", "JEE Advanced 2023: All India Rank 3,857", "Placing among the top 2% of candidates", "2023", 0),
    ("recognition", "Sunsure Ujjwala Nari Scholarship", "₹2 lakh for scholastic and overall excellence; one of 4 recipients at IIT Delhi", "2025", 1),
    ("recognition", "Budhwanti Mrig Memorial Educational Scholarship", "₹1 lakh per annum; one of 2 recipients at IIT Delhi", "2024", 2),
    ("recognition", "Machine Learning Specialization, Stanford University", "Certified in regression, classification and reinforcement learning", "Dec 2025", 3),
    ("leadership", "Managing Director, EnVogue (IIT Delhi fashion club)", "Elected to lead the club's creative and strategic direction and initiatives", "2025–26", 1),
    ("leadership", "Advisory Panel Member, Fashion Club", "Advise on creative initiatives, club operations and organisational growth", "2026–27", 2),
    ("leadership", "Events Activity Head, Rendezvous", "Led logistics and cross-functional teams to execute a major club event", "2024", 3),
    ("leadership", "Executive, BETA (Biotechnology department)", "Coordinated academic events and peer engagement", "2024–25", 4),
]

SKILLS = [
    ("languages", ["Python", "C++", "C", "Java", "SQL", "JavaScript", "TypeScript"]),
    ("backend", ["FastAPI", "PostgreSQL", "REST APIs", "Django"]),
    ("ai", ["LLM applications", "RAG", "LangChain", "LangSmith", "OpenAI / Azure OpenAI", "Semantic Kernel", "Chainlit", "Embeddings"]),
    ("tools", ["React", "Streamlit", "Plotly", "Pandas & NumPy", "Git & GitHub"]),
]


class Command(BaseCommand):
    help = "Load portfolio content (from the CV) into the database. Safe to re-run."

    def handle(self, *args, **options):
        slugs = []
        for item in PROJECTS:
            item = dict(item)
            slug = item.pop("slug")
            slugs.append(slug)
            Project.objects.update_or_create(slug=slug, defaults=item)
        Project.objects.exclude(slug__in=slugs).delete()

        Experience.objects.all().delete()
        for item in EXPERIENCE:
            Experience.objects.create(**item)

        Education.objects.all().delete()
        for item in EDUCATION:
            Education.objects.create(**item)

        Highlight.objects.all().delete()
        for category, title, detail, period, order in HIGHLIGHTS:
            Highlight.objects.create(category=category, title=title, detail=detail, period=period, sort_order=order)

        Skill.objects.all().delete()
        order = 0
        for category, names in SKILLS:
            for name in names:
                order += 1
                Skill.objects.create(name=name, category=category, sort_order=order)

        self.stdout.write(self.style.SUCCESS("Portfolio content loaded."))
