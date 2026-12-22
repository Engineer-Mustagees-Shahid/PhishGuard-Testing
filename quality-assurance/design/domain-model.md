# Domain Model

**Project:** PhishGuard  
**Status:** Reviewed against Django model definitions

The persistent domain model contains two application-level entities.

## CustomUser

Implemented in `accounts/models.py`; extends Django `AbstractUser`, removes the default `username`, and uses unique email as `USERNAME_FIELD`. `first_name` and `last_name` are required through `REQUIRED_FIELDS`.

## ScanHistory

Implemented in `scanner/models.py`; stores successful scan records for authenticated users. Fields: `user` (FK to `settings.AUTH_USER_MODEL`), `url` (URLField, max length 2048), `prediction` (CharField, max length 20), `phishing_probability` (FloatField), and `scanned_at` (DateTimeField populated on creation). The user relationship uses `CASCADE` and `related_name='scan_history'`; records are ordered newest first.

## Relationship

One `CustomUser` can have many `ScanHistory` records; each record belongs to exactly one user. Deleting a user cascades to their scan records. Guest scans are not persisted. There are no separate application-level `Scan` or `Prediction` models; prediction details are stored in `ScanHistory`. Rate-limit counters are cache data, not relational entities.

```mermaid
classDiagram
 class AbstractUser
 class CustomUser
 class ScanHistory
 AbstractUser <|-- CustomUser
 CustomUser "1" --> "0..*" ScanHistory
```

Verified against `accounts/models.py` and `scanner/models.py`. Database migration consistency should be checked separately before claiming schema verification.