# VIP Academy — Copilot instructions

- Project type: Django project with a single app `academy` at repo root.
- Entrypoint: always use Django management commands from project root (do NOT run app modules directly).
  - Install deps: `python -m pip install -r requirements.txt` (if present)
  - Run migrations: `python manage.py migrate`
  - Show migrations: `python manage.py showmigrations`
  - Run dev server: `python manage.py runserver`
  - Shell: `python manage.py shell`
  - Tests: `python manage.py test`

- Common ImportError: "attempted relative import with no known parent package"
  - Causes: running `python academy/*.py` directly or missing package init.
  - Fixes:
    - Run via `manage.py`.
    - Ensure `academy/__init__.py` exists (ASCII-only).
    - Ensure `'academy'` is present in `INSTALLED_APPS` in `your_project/settings.py`:
      ```python
      INSTALLED_APPS = [
          'django.contrib.admin',
          # ...
          'academy',
      ]
      ```
    - Alternative short-term fix: use absolute imports (`from academy.models import ...`) but prefer package context.

- Key files and patterns:
  - `manage.py` — project entrypoint.
  - Project `urls.py` — includes `academy.urls`.
  - `academy/models.py` — domain models (Player, Coach, Batch, Drill, Playlist, etc.).
  - `academy/admin.py` — admin registrations and ModelAdmin patterns (see PlayerAdmin: list_display, list_filter, search_fields).
  - `settings.py` — DB, INSTALLED_APPS, DEBUG.
  - Conventions: admin registrations use `admin.site.register(Model)`; custom admin via `ModelAdmin`.

- Debugging tips:
  - Use `python manage.py shell` to import models and verify app registration:
    `from academy.models import Player; Player.objects.count()`
  - If you see "invalid character" SyntaxError, check for non-ASCII characters (e.g., em dashes) and remove them.
  - Verify virtualenv/requirements if import errors reference missing packages.

- Scope notes for AI agents:
  - Make changes with respect to Django conventions and existing admin patterns.
  - Prefer small, focused edits (e.g., add `__init__.py`, update INSTALLED_APPS, fix imports).
  - When adding instructions or tests, reference concrete project files and show exact commands.

If any section is incomplete or you want me to run repo checks (tests, flake, non-ASCII scan) or commit & push these changes for you, tell me which action to take.