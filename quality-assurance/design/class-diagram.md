# Backend Class Design

**Project:** PhishGuard  
**Status:** Reviewed against implementation

Actual model classes:
- `CustomUser` (`accounts/models.py`) extends Django `AbstractUser`, removes the default username and uses unique email as the login identifier.
- `ScanHistory` (`scanner/models.py`) stores successful scan records for authenticated users and references the configured user model.

Actual form classes:
- `UserRegistrationForm` extends `UserCreationForm` and uses `CustomUser`.
- `UserLoginForm` extends `AuthenticationForm` and uses an email login field.

The scanner components are functions, not classes: `scan_api`, `validate_url`, `scan_url`, `predict_url`, and `extract_url_features`. The scan view coordinates request handling and conditional persistence; the service is a thin delegation layer; predictor performs model inference.

```mermaid
classDiagram
 class AbstractUser
 class CustomUser
 class ScanHistory
 class UserCreationForm
 class UserRegistrationForm
 class AuthenticationForm
 class UserLoginForm
 AbstractUser <|-- CustomUser
 UserCreationForm <|-- UserRegistrationForm
 AuthenticationForm <|-- UserLoginForm
 CustomUser "1" --> "0..*" ScanHistory
```

Do not represent standalone functions as classes merely to make the diagram appear object-oriented. See `accounts/models.py`, `accounts/form.py`, `scanner/models.py`, `scanner/views.py`, `scanner/services.py`, and `ml_engine/predictor.py`.