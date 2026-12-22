# PhishGuard — System Architecture

PhishGuard is a Django web application with a separate ML inference module. Users submit URL strings through the web interface or scan API. The scanner view checks HTTP method and rate limit, validates the URL, calls the scanner service, and delegates prediction to the ML predictor. The feature extractor creates the 21 URL-derived features consumed by the Random Forest model. The result and phishing probability are returned to the client.

Accounts use the custom `CustomUser` model. `ScanHistory` stores URL, prediction, probability and timestamp for successful scans by authenticated users only. Guest scans are not persisted. The application currently uses SQLite for relational persistence and Redis through Django's cache framework for shared rate-limit counters.

Key responsibilities:
- `scanner/views.py`: request/response handling, validation invocation, prediction orchestration and conditional history persistence.
- `scanner/validation.py`: URL format and allowed-scheme checks.
- `scanner/services.py`: thin delegation to prediction.
- `ml_engine/predictor.py`: model inference.
- `ml_engine/feature_extractor.py`: 21-feature extraction.
- `accounts`: registration, login, logout and custom user model.

The current scanner classifies URL strings; it does not crawl or execute submitted websites. Keep model feature ordering compatible, restrict history to its owner, and treat probabilities as model estimates rather than guarantees. Rate limiting is 10 requests per client IP in 60 seconds, using Redis cache counters when workers share the same Redis configuration.