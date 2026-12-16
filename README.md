# Eshita Verma — Pink Editorial Portfolio 🎀

A responsive Django portfolio with a soft-pink editorial design. It includes a homepage, project listing and detail pages, an about page, experience/education/skills sections, and a Django admin to edit content without changing templates.

## Design direction

- Ivory backgrounds, blush and dusty-rose accents, deep plum text
- Playfair Display + DM Sans typography
- Editorial project cards, subtle details, responsive mobile navigation
- Django templates + CSS/vanilla JavaScript (no React build step required)

## Run locally

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py seed_portfolio
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` for the site and `http://127.0.0.1:8000/admin/` to edit content.

## Content

All portfolio content comes from your CV and lives in `portfolio/management/commands/seed_portfolio.py`.
Edit that file, then run `python manage.py migrate && python manage.py seed_portfolio`.
Re-running makes the database match the file (GitHub/live URLs added in `/admin/` on projects are kept).
Render's free tier has no persistent disk, so make sure your build or start command runs both commands above on every deploy.

Still to do:
1. Add `github_url` / `live_url` to each project (in `/admin/`, or add the keys to the seed file). Links are the biggest credibility boost.
2. Fill in the optional `takeaway` field per project ("what I learned / would do next").
3. Keep your CV filename as `eshitacv.pdf` (the site links to it).

## Add or edit portfolio content

The Django admin manages:
- **Projects:** title, summary, longer description, technologies, featured status, GitHub URL and live demo URL.
- **Experience:** role, organization, period and description.
- **Education:** institution, qualification, period and details.
- **Skills:** category and display order.

Run `python manage.py seed_portfolio` once for starter content. It is safe to rerun for the seeded project slugs; review entries before publishing.

## Before deployment

- Set `DJANGO_SECRET_KEY` to a secure secret.
- Set `DJANGO_DEBUG=0`.
- Set `DJANGO_ALLOWED_HOSTS` to your deployed domain(s).
- Run `python manage.py collectstatic` as part of deployment.
- Configure HTTPS and your hosting platform's database/storage recommendations.
- Do not commit secrets, `.env` files, API keys, or private company code.

`requirements.txt` includes WhiteNoise and Gunicorn for a straightforward production deployment path. Hosting configuration varies by provider.
