# Deals API — Progress, Goals, and Implementation Plan

## 1. Progress Made So Far

A FastAPI-based Deals API project is now present in the repository.

### Existing structure

- FastAPI application entry point: `app/main.py`
- API routes: `app/api/v1/endpoints.py`
- Campaign model: `app/models/campaign.py`
- Discount business logic: `app/services/discount_service.py`
- Database configuration: `app/core/database.py`
- Docker Compose environment: `docker-compose.yml`
- Project documentation: `README.md`
- Dependency definitions: `requirements.txt`
- Business and campaign contract tests:
  - `tests/business/`
  - `tests/contract/`

### API capabilities already represented

The repository includes campaign and discount-related functionality, indicating that some of the intended deals behavior has already been implemented. Swagger UI is available through FastAPI and can be used to inspect and exercise the HTTP API. Swagger is documentation and testing support; it is not a separate application UI.

---

## 2. Things We Want to Implement

### Deals API

- Complete and stabilize all campaign, discount, and product-deal endpoints
- Validate requests and provide consistent HTTP errors
- Support authentication and role-based authorization
- Confirm behavior for staff and customer workflows
- Integrate with Kong as the API gateway
- Add database migrations and reliable environment configuration
- Harden API configuration for production
- Configure Swagger/OpenAPI appropriately for each environment

### API automation

- Unit tests for discount and campaign business rules
- API integration tests using pytest
- HTTP test client implementation using HTTPX or Requests
- OpenAPI contract validation
- Authentication and authorization tests
- Validation and error-response tests
- Database state assertions
- Tests for behavior through Kong
- Gateway tests for routing, CORS, authentication, rate limiting, and upstream failures
- JUnit reports and code coverage reporting
- Environment-specific configuration rather than hardcoded URLs

### Browser automation

- No browser automation is required for Swagger or the Deals API itself
- Selenium is not preferred for a new setup
- Playwright should be used for the staff and customer web applications
- Web automation will remain in the separate web repositories

### Mobile automation

- Appium should be used for iOS and Android applications
- Mobile automation will remain in the separate iOS and Android repositories
- API contract tests should run independently of UI and mobile test suites

### Jenkins

- Pipeline for the API repository
- Jenkins stages for linting, testing, building, container startup, deployment, and reporting
- Docker image build and registry publication
- API test execution directly and through Kong
- Failure handling and artifact collection
- Promotion through non-production and production environments

### Docker

- Docker image for the FastAPI application
- Docker Compose support for local integration testing
- Separate containers for API, database, and supporting services
- Automated startup and shutdown of test environments
- Avoid installing automation dependencies in the production API image

### Kong gateway

- Route external staff and customer requests to the Deals API
- Configure authentication and authorization policies
- Configure CORS and rate limiting
- Validate and document upstream API paths
- Test API behavior through Kong, not only directly
- Keep the internal API protected from direct external access where appropriate

---

## 3. Plan

## Phase 1 — API verification

1. Confirm dependencies are installed.
2. Start the API and database.
3. Run the existing unit and contract tests.
4. Review Swagger/OpenAPI documentation.
5. Verify existing endpoint behavior manually and by test.
6. Document missing or inconsistent behavior.
7. Add or update tests before changing disputed business behavior.

## Phase 2 — API completion and hardening

1. Complete campaign and discount endpoint behavior.
2. Standardize request models and response schemas.
3. Standardize validation and error responses.
4. Add authentication and staff/customer authorization.
5. Define environment variables for database, authentication, and service configuration.
6. Add database migrations if they are not already provided.
7. Ensure Swagger reflects every deployed endpoint and schema accurately.
8. Restrict or protect Swagger in production where appropriate.

## Phase 3 — API automation framework

Use pytest as the primary automation framework.

```text
tests/
  unit/
  api/
  contract/
  gateway/
  fixtures/
```

Use the following test tooling:

- pytest for test discovery and execution
- HTTPX or Requests for API calls
- Pydantic and OpenAPI tooling for contract validation
- pytest-cov for coverage
- JUnit XML for Jenkins reporting
- Playwright for web UI testing, if and when browser tests are required
- Appium for iOS and Android UI testing

Expected API test categories:

- Deals and campaign CRUD behavior
- Discount calculation and business rules
- Request validation
- Authentication and permission checks
- Direct API responses
- Kong-routed API responses
- Error handling
- Database consistency
- Gateway policy behavior
- Backward compatibility of API contracts

## Phase 4 — Local Docker environment

1. Build the API Docker image.
2. Start the API and database using Docker Compose.
3. Add Kong and supporting gateway configuration to the integration environment.
4. Run migrations and seed required test data.
5. Run API tests against both the direct API and Kong URLs.
6. Tear down containers after test completion.

Example test environment:

```ini
API_BASE_URL=http://api:8000
KONG_BASE_URL=http://kong:8000
```

Keep test configuration in environment variables or a dedicated configuration module.

## Phase 5 — Jenkins pipeline

Recommended Jenkins stages:

```text
1. Checkout repository
2. Install dependencies
3. Run static analysis and linting
4. Run unit and business-rule tests
5. Run API contract tests
6. Build Docker API image
7. Start API, database, and Kong
8. Apply test configuration
9. Run integration tests directly against the API
10. Run gateway tests through Kong
11. Generate JUnit and coverage reports
12. Push image to the registry
13. Stop test containers
14. Deploy to the target environment
```

A Jenkins pipeline should fail the build when:

- Code quality checks fail
- Unit or integration tests fail
- API and OpenAPI contracts differ unexpectedly
- Docker image creation fails
- API startup health checks fail
- Kong routing or gateway tests fail
- Required security tests fail

## Phase 6 — Deployment

1. Build and tag the API image once.
2. Publish the immutable image to the container registry.
3. Deploy the same image through environment promotion.
4. Supply environment-specific secrets and configuration at runtime.
5. Run health and smoke tests after deployment.
6. Roll back when health or smoke tests fail.
7. Retain JUnit, coverage, container, and deployment logs as artifacts.

## Phase 7 — Client application automation

### Web applications

- Staff web repository: Playwright Python or Playwright through its chosen language
- Customer web repository: Playwright Python or Playwright through its chosen language
- Test the UI through Kong
- Add contract tests to catch unexpected API changes
- Keep UI tests separate from API unit tests

### Mobile applications

- iOS repository: Appium test suite
- Android repository: Appium test suite
- Test against a dedicated integration environment
- Validate staff/customer permissions and workflows
- Keep API behavior tests in this API repository

### Continuous validation

The UI and mobile repositories should trigger or consume API contract tests so changes in API behavior cannot silently break staff or customer applications.

---

## Tool Selection Summary

| Area | Selected approach |
|---|---|
| API framework | FastAPI |
| API test framework | pytest |
| HTTP test client | HTTPX or Requests |
| Contract testing | Pydantic and OpenAPI validation |
| Web UI automation | Playwright |
| Mobile UI automation | Appium |
| API build | Docker |
| API orchestration | Docker Compose |
| CI/CD | Jenkins |
| API gateway | Kong |
| Test reporting | JUnit XML and coverage reports |

Swagger is part of the API documentation and testing toolchain; it does not replace API automation. The main automation should call the API directly and through Kong, while Playwright and Appium should remain focused on their respective web and mobile applications.