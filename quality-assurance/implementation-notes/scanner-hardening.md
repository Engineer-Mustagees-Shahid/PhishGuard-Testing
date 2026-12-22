# PhishGuard — Scanner API Hardening

**Version:** 1.1  
**Reference:** PR #27 — `fix/scanner-hardening`

The public scan API remains available to guest and authenticated users. Request protections reject malformed input and limit repeated requests before model inference.

## Request flow

```mermaid
flowchart TD
 A[POST scan API] --> B{Allowed method?}
 B -->|No| C[405]
 B -->|Yes| D[Check IP limit]
 D --> E{More than limit?}
 E -->|Yes| F[429]
 E -->|No| G[Validate URL]
 G --> H{Valid?}
 H -->|No| I[400]
 H -->|Yes| J[ML prediction]
 J --> K{Authenticated?}
 K -->|Yes| L[Save ScanHistory]
 K -->|No| M[Skip persistence]
 L --> N[Return result]
 M --> N
```

## Rate-limit policy

| Setting | Value |
|---|---|
| Maximum | 10 requests |
| Window | 60 seconds |
| Key basis | Client IP digest |
| Excess response | HTTP 429 |
| Backend | Django cache with Redis (`django_redis.cache.RedisCache`) |
| Redis DB | 1 |
| Configured address | `redis://127.0.0.1:6379/1` |

Counters are separate from ML features. Multiple workers share counters only when they use the same Redis instance and cache configuration. If Redis is unavailable, shared rate-limit enforcement cannot be relied upon. Behind a proxy/load balancer, configure trusted client-IP handling and do not blindly trust client-supplied forwarded headers.

## URL validation

The validator checks non-empty string input, whitespace, HTTP/HTTPS scheme, hostname, numeric port syntax and valid port range. These checks validate URL syntax, not website safety.

## Error handling and persistence

Unexpected scan exceptions are logged server-side and clients receive a generic error. Guest scans are allowed but not stored. Successful authenticated scans are saved in `ScanHistory`. History endpoints require authentication and filter by the current user.

## Test evidence and deployment limits

PR #27 added validation, scan API, rate-limit and generic-error tests; the PR description recorded that tests had not yet been executed locally at that time. Later evidence is recorded in `docs/quality/test-evidence/django-test-results.txt` (38 passed) and GitHub Actions runs #23 and #24. Run `python manage.py test scanner` before reporting a new pass. Record actual output/date.

Production checklist: verify Redis and shared counters across workers; trusted proxy/client-IP handling; concurrent multi-worker behaviour; logging configuration; generic errors; scanner tests; real-model end-to-end scan; and rate-limit thresholds. Related source: `scanner/views.py`, `scanner/rate_limit.py`, `scanner/validation.py`, `scanner/services.py`, `scanner/tests.py`, `ml_engine/predictor.py`.