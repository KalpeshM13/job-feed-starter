# Notes

- **What broke:**
  1. `min_years()` picked `nums[-1]` (highest number) instead of the minimum, dropping `"0-2 yrs"` and `"1-3 years"` posts.
  2. `normalize_city()` checked `CITY_ALIASES` without `.lower()`, so `"Bangalore"` did not map to `"Bengaluru"`.
  3. `dedupe()` was case-sensitive on company/title/city and did not ignore `utm_` URL tracking params.
  4. Plain `pytest` could not import `jobfeed` without `pythonpath = .`.
- **What changed:** Fixed `min_years`, `normalize_city`, and `dedupe` in `jobfeed/feed.py`; added `search()`, `app.py` (`GET /jobs`), `index.html`, `pytest.ini`, and `tests/test_search.py`.
- **Threw away:** Nothing removed; `tests/test_feed.py` and `data/jobs.json` were kept untouched.
