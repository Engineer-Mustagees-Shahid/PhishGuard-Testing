# PhishGuard — Machine Learning Pipeline

**Version:** 1.1  
**Status:** Updated to reflect the V3 runtime implementation  

PhishGuard classifies submitted URL strings as Legitimate or Phishing using 21 URL-derived features and a trained Random Forest model. The runtime pipeline validates the request, extracts features, applies the V3 model and threshold, and returns a label and phishing probability. It does not visit or execute the submitted website.

The scanner view enforces POST and the configured limit of 10 requests per client IP per 60-second window. `scanner.services.scan_url` delegates to `ml_engine.predictor.predict_url`; `ml_engine.feature_extractor` supplies the 21-feature schema. The V3 artifact is `ml_engine/model/random_forest_v3_group.pkl`. Successful results are persisted in `ScanHistory` only for authenticated users; guest scans are not stored.

Training scripts are development-time tools, not part of each request. V3 evaluation uses a group-aware split. Keep feature names/order and model metadata compatible. Evaluate precision, recall, F1, confusion matrix and ROC-AUC where applicable; false negatives require particular attention. Verify real artifact loading in the target environment before claiming end-to-end readiness.

Related files: `ml_engine/feature_extractor.py`, `ml_engine/predictor.py`, `scanner/views.py`, `scanner/services.py`, `scanner/validation.py`, `scanner/models.py`.