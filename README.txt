SESSION 25 - CI/CD + DASHBOARD FILES
=====================================
Put these inside your support-bot folder (next to rag_bot.py).

FILES:
  .github/workflows/test.yml  - runs tests automatically on every PR (GitHub Actions)
  test_ci.py                  - lightweight checks (NO API key, free, always green)
  dashboard.py                - builds your quality dashboard (text + dashboard.html)
  GITHUB_SETUP_STEPS.txt      - how to put your bot on GitHub (one time)

RUN LOCALLY (to test before pushing):
  pytest test_ci.py -v        - see the checks pass
  python dashboard.py         - see your dashboard + create dashboard.html

THEN:
  push to GitHub -> open a Pull Request -> watch the green check appear.
