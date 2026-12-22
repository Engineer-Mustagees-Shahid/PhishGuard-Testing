# URL Scanning Activity Diagram

**Project:** PhishGuard  
**Status:** Reviewed against backend implementation

```mermaid
flowchart TD
 A([Start]) --> B[User submits URL]
 B --> C{POST request?}
 C -->|No| D[Return 405]
 C -->|Yes| E[Apply IP rate limit]
 E --> F{Limit exceeded?}
 F -->|Yes| G[Return 429]
 F -->|No| H[Validate URL]
 H --> I{Valid?}
 I -->|No| J[Return 400]
 I -->|Yes| K[Call scan_url]
 K --> L[predict_url and extract 21 features]
 L --> M[Random Forest inference]
 M --> N[Return label and probability]
 N --> O{Authenticated?}
 O -->|Yes| P[Save ScanHistory]
 O -->|No| Q[Skip persistence]
 P --> R[Return 200 JSON]
 Q --> R
```

The scan API accepts POST only, applies a 10 requests / 60 seconds per-client-IP limit, validates before inference, and persists successful scan records only for authenticated users. Guest scans are not persisted. Unexpected inference or persistence exceptions are logged and return a generic HTTP 500 response. The workflow represents the current implementation, not a proposed design.
