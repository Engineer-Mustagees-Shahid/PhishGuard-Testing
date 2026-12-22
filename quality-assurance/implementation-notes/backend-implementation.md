# PhishGuard — Backend Implementation Report

**Version:** 1.1  
**Status:** Implementation-aligned documentation

This report describes the existing Django backend and does not claim that unexecuted tests passed.

| Component | Responsibility | Source |
|---|---|---|
| Django project | Settings and URL routing | `PhishGuard/settings.py`, `PhishGuard/urls.py` |
| Accounts | Registration, login, logout, profile and password change | `accounts/views.py`, `accounts/form.py`, `accounts/models.py` |
| Scanner | Scan API and history page/API | `scanner/views.py`, `scanner/urls.py` |
| URL validation | URL syntax and scheme validation | `scanner/validation.py` |
| Scan service | Delegates URL to predictor | `scanner/services.py` |
| Rate limiter | Per-client-IP request limits | `scanner/rate_limit.py` |
| ML inference | Feature extraction and prediction | `ml_engine/feature_extractor.py`, `ml_engine/predictor.py` |
| Persistence | Authenticated scan records | `scanner/models.py` |

## Scan flow

1. Client sends POST to `/scanner/scan_api/`.
2. View enforces method and applies rate limit.
3. URL is validated before inference.
4. `scan_url()` delegates to `predict_url()`.
5. Predictor extracts 21 URL features and obtains model output.
6. Successful result is saved only for authenticated users.
7. API returns label and phishing probability; unexpected failures are logged and return a generic error.

Guest users may scan but results are not persisted. Validation is syntactic and does not certify destination safety; the scanner does not automatically fetch or execute the submitted website.

## Models and access

`CustomUser` extends `AbstractUser`, removes username and uses unique email as login identifier. `ScanHistory` stores user, URL, prediction, phishing probability and timestamp. There are no separate `Scan` or `Prediction` models. History access requires authentication and is filtered to the current user.

## Endpoint summary

| Endpoint | Method | Access | Purpose |
|---|---|---|---|
| `/scanner/scan/` | GET | Public | Scanner page |
| `/scanner/scan_api/` | POST | Public, rate-limited | URL prediction |
| `/scanner/history/` | GET | Authenticated | History page |
| `/scanner/history/api/` | GET | Authenticated | User history data |
| `/accounts/register/` | GET, POST | Public | Registration |
| `/accounts/login/` | GET, POST | Public | Login |
| `/accounts/logout/` | POST | Authenticated | Logout |
| `/accounts/profile/` | GET, POST | Authenticated | Profile |
| `/accounts/change-password/` | GET, POST | Authenticated | Password change |

## Rate limiting and verification

The scan API allows 10 requests per client IP within 60 seconds using Django cache with Redis backend. Multi-worker consistency depends on workers sharing the same Redis instance and configuration. Proxy/client-IP handling must not trust arbitrary forwarded headers.

Tests exist in `accounts/tests.py` and `scanner/tests.py`; test presence alone is not evidence of a pass. Some tests mock prediction and therefore do not prove real model artifact loading. Run `python manage.py check` and `python manage.py test accounts scanner`, then verify a real scan in the intended environment and record actual output/date.

Known boundaries: guest scans are not stored; history is owner-scoped; URL content is not crawled; Redis availability affects shared throttling; production readiness requires separate verification.