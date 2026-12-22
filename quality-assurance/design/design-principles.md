# PhishGuard — Design Principles and Patterns

**Version:** 1.1  
**Status:** Evidence-based design assessment

This document records principles tied to implementation evidence. A framework feature or small wrapper is not automatically a named design pattern.

| Principle | Evidence | Application and boundary |
|---|---|---|
| Separation of concerns | `accounts/`, `scanner/`, `ml_engine/` | Account workflows, scan request handling and ML inference are separate modules; the scanner view still coordinates request steps. |
| Model/inference separation | `scanner/services.py`, `ml_engine/predictor.py` | The scanner service delegates prediction; it is a thin function, not a large service layer. |
| Encapsulation of persistent data | `accounts/models.py`, `scanner/models.py` | Django models define `CustomUser` and `ScanHistory`. |
| Input validation | `scanner/validation.py` | URL syntax and supported schemes are checked before inference; this does not prove a site is safe. |
| Defensive error handling | `scanner/views.py` | Unexpected failures are logged and generic errors returned; deployment logging still needs verification. |
| Least-privilege history access | `scanner/views.py` | History is authenticated and scoped to the current user; public scanning is intentional. |
| Framework reuse | Django auth, forms, ORM and cache | Framework facilities are used; this alone does not prove a custom design pattern. |

No GoF pattern is claimed without evidence of its defining structure. In particular, `scan_url()` is a thin delegation boundary, and Django ORM/authentication use does not establish custom Repository, Factory, Strategy or Observer patterns.

Trade-offs: inference separation improves independent inspection, but the view coordinates validation, persistence and response construction. IP throttling depends on shared Redis configuration. Guest scans are not retained. URL-only analysis does not inspect page content, redirects or runtime behaviour.

Review after architectural changes: confirm source references, history ownership, model schema compatibility, and only add named patterns when demonstrated. Related files include `accounts/models.py`, `accounts/views.py`, `scanner/models.py`, `scanner/views.py`, `scanner/services.py`, `scanner/validation.py`, `scanner/rate_limit.py`, `ml_engine/feature_extractor.py` and `ml_engine/predictor.py`.