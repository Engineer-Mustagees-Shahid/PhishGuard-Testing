# PhishGuard — Database ER Diagram

**Version:** 1.1  
**Status:** Reviewed

The application has two application-level models: `CustomUser` and `ScanHistory`. There are no separate `Scan` or `Prediction` models; prediction data is stored directly in `ScanHistory`.

```mermaid
erDiagram
 CUSTOM_USER ||--o{ SCAN_HISTORY : has
 CUSTOM_USER {
  bigint id PK
  string email UK
  string password
  string first_name
  string last_name
  boolean is_active
  boolean is_staff
  boolean is_superuser
 }
 SCAN_HISTORY {
  bigint id PK
  bigint user_id FK
  string url
  string prediction
  float phishing_probability
  datetime scanned_at
 }
```

`CustomUser` extends Django `AbstractUser`, removes `username`, and uses unique email as `USERNAME_FIELD`. `ScanHistory.user` references `settings.AUTH_USER_MODEL`, uses cascade deletion and `related_name='scan_history'`. One user can have many scan records; every record belongs to one user. Guest scans are not persisted, so the user foreign key is required. A user can access only their own history.

The rate limiter uses temporary Redis cache data (10 requests per IP per 60 seconds); it is not a relational entity and is excluded from the ER diagram.

References: `accounts/models.py`, `scanner/models.py`, `accounts/migrations/0001_initial.py`, `scanner/migrations/0001_initial.py`, `scanner/rate_limit.py`.