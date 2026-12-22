# PhishGuard Testing

A dedicated repository for the **Software Quality Engineering (SQE)** work around [PhishGuard](https://github.com/Aleem-Ghafoor/PhishGuard), an AI-assisted phishing URL detection web application.

This repository keeps the application source used for testing together with automated and manual test assets, quality-assurance documentation, and test evidence. It is maintained separately from the original PhishGuard repository; SQE changes here do not modify the original repository.

> **Scope:** This repository is for academic testing and quality-assurance activities. A successful test run does not by itself establish that the application is production-ready or secure against every threat.

## Repository contents

| Directory | Purpose |
|---|---|
| [`source/PhishGuard/`](source/PhishGuard/) | Django application source, ML engine, datasets, application documentation, and dependencies |
| [`testing/manual/`](testing/manual/) | Manual test assets and scanner test material |
| [`testing/api/`](testing/api/) | API test collections and related assets (Postman) |
| [`testing/automation/selenium/`](testing/automation/selenium/) | Selenium browser automation tests |
| [`testing/performance/`](testing/performance/) | Performance test plans and scripts (JMeter) |
| [`quality-assurance/`](quality-assurance/) | Architecture, design, implementation notes, peer reviews, requirements, test design, and test plans |
| [`test-evidence/`](test-evidence/) | Evidence organized by execution results, manual testing, peer review, performance, and Selenium |
| [`reports/`](reports/) | Black-box testing, execution, and supporting report directories |
| [`.github/workflows/`](.github/workflows/) | GitHub Actions CI workflow |
 
## Application overview

PhishGuard is a Django web application that accepts a URL and uses a machine-learning model to classify it as **Legitimate** or **Phishing**. The application includes user accounts, URL scanning, prediction output, and scan history for authenticated users.

The current scanner implementation includes URL validation and a per-client-IP rate limit of **10 POST requests per 60-second window**. The development setup uses Django's local-memory cache; deployments with multiple workers or instances require a shared cache backend for consistent rate limiting. See [scanner hardening notes](source/PhishGuard/docs/scanner-hardening.md).

A model prediction is an automated risk estimate, not a guarantee that a URL is safe or malicious. Treat suspicious links carefully even when a scan reports them as legitimate.

## Technology stack

- **Backend:** Python, Django
- **Machine learning:** scikit-learn, Pandas, NumPy, Joblib
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite in the current development configuration
- **Testing:** Django test framework, pytest, Selenium, Postman, JMeter
- **CI:** GitHub Actions
- **Large artifacts:** Git LFS

## Large files and Git LFS

The repository uses Git LFS for large machine-learning model and dataset files. Install Git LFS and pull the tracked objects after cloning; otherwise, the working tree may contain LFS pointer files instead of the actual assets.

```bash
git lfs install
git lfs pull
```

The tracked large artifacts include Random Forest model files and versioned URL-feature CSV datasets under `source/PhishGuard/`.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Engineer-Mustagees-Shahid/PhishGuard-Testing.git
cd PhishGuard-Testing
```

### 2. Retrieve Git LFS assets

Install [Git LFS](https://git-lfs.com/) if it is not already installed, then run:

```bash
git lfs install
git lfs pull
```

### 3. Create a Python virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install application and test dependencies

```bash
python -m pip install --upgrade pip
pip install -r source/PhishGuard/requirements.txt
pip install -r requirements-test.txt
```

For browser automation, install the Node.js dependencies:

```bash
cd testing/automation/selenium
npm ci
```

### 5. Configure the Django environment

Return to the repository root, then move into the application directory:

```bash
cd ../../..
cd source/PhishGuard
```

Create a local `.env` file using the provided `.env.example` as a reference. Set your own Django `SECRET_KEY`; do not commit real secrets or share them publicly.

### 6. Run Django checks and tests

From `source/PhishGuard/`:

```bash
python manage.py check
python manage.py migrate
python manage.py test -v 2
```

### 7. Run machine-learning tests

From `source/PhishGuard/`:

```bash
python -m pytest ml_engine/test_feature_extractor.py ml_engine/test_prediction_cases.py -v
```

### 8. Run Selenium browser tests

Start the Django application in one terminal from `source/PhishGuard/`:

```bash
python manage.py runserver 127.0.0.1:8000
```

In another terminal, from `testing/automation/selenium/`:

```bash
npm ci
npm test
```

The Selenium suite uses the local application URL. Its configuration and test requirements are maintained in the Selenium directory.

## Test execution snapshot

The following results were obtained during local test execution for this repository's current test setup:

| Test area | Result |
|---|---:|
| Django application tests | 11 passed |
| Machine-learning tests (pytest) | 22 passed |
| Selenium browser tests | 3 passed |
| **Total** | **36 passed** |

These are recorded local execution results, not a claim that a GitHub Actions run for every commit has passed. The CI workflow is located at [`.github/workflows/django-tests.yml`](.github/workflows/django-tests.yml); check the repository's **Actions** tab for the latest hosted run status.

## Continuous integration

The GitHub Actions workflow is configured to run the project checks and test suites on repository updates. It checks out Git LFS assets, installs Python and Node.js dependencies, runs Django and ML tests, prepares the database, starts the application, and executes Selenium browser tests. Selenium logs and screenshots are uploaded as workflow artifacts when generated.

## Quality-assurance materials

Use the following directories to navigate the SQE deliverables:

- [Architecture](quality-assurance/architecture/)
- [Design](quality-assurance/design/)
- [Implementation notes](quality-assurance/implementation-notes/)
- [Peer reviews](quality-assurance/peer-reviews/)
- [Requirements](quality-assurance/requirements/)
- [Test design](quality-assurance/test-design/)
- [Test plans](quality-assurance/test-plans/)
- [Test evidence](test-evidence/)
- [Reports](reports/)

Some report and evidence materials may be added or finalized as the SQE work progresses. The directory layout is provided to keep those deliverables organized.

## Related project

- **Original application repository:** [Aleem-Ghafoor/PhishGuard](https://github.com/Aleem-Ghafoor/PhishGuard)
- **This testing repository:** [Engineer-Mustagees-Shahid/PhishGuard-Testing](https://github.com/Engineer-Mustagees-Shahid/PhishGuard-Testing)

## Security and configuration

- Keep `.env`, credentials, API tokens, and production secrets out of version control.
- Use a unique local Django secret key.
- Do not treat ML predictions as definitive security verdicts.
- The included Django development server and SQLite configuration are for local testing, not production deployment.
