# Backend Sequence Diagrams

**Project:** PhishGuard  
**Status:** Reviewed against backend implementation

## URL scan

```mermaid
sequenceDiagram
 actor Client
 participant View as scan_api
 participant Limit as rate limiter
 participant Validator as validate_url
 participant Service as scan_url
 participant Predictor as predict_url
 participant Extractor as feature extractor
 participant Model as Random Forest
 participant DB as ScanHistory
 Client->>View: POST scan request
 View->>Limit: Check client IP
 alt Rate exceeded
  Limit-->>Client: HTTP 429
 else Allowed
  View->>Validator: Validate URL
  alt Invalid
   Validator-->>Client: HTTP 400
  else Valid
   View->>Service: scan_url(url)
   Service->>Predictor: predict_url(url)
   Predictor->>Extractor: Extract 21 features
   Extractor->>Model: Predict probability
   Model-->>Predictor: Probability and label
   Predictor-->>View: Prediction result
   opt Authenticated user
    View->>DB: Create ScanHistory
   end
   View-->>Client: HTTP 200 JSON
  end
 end
```

## History retrieval

```mermaid
sequenceDiagram
 actor Client
 participant View as history API
 participant DB as ScanHistory
 Client->>View: GET history
 View->>View: Require authentication
 View->>DB: Filter by request.user
 DB-->>View: User's records
 View-->>Client: HTTP 200
```

The scan API is public but history endpoints require authentication and are scoped to the current user. Registration uses `UserRegistrationForm` and `CustomUser`; login authenticates and establishes a Django session; logout is POST-only. Unexpected prediction or persistence errors are logged and return a generic HTTP 500 response.

Verification references: `PhishGuard/urls.py`, `accounts/urls.py`, `accounts/views.py`, `accounts/form.py`, `scanner/urls.py`, `scanner/views.py`, `scanner/validation.py`, `scanner/rate_limit.py`, `scanner/services.py`, `ml_engine/predictor.py`.