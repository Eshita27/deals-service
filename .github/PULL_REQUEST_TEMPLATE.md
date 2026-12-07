## 🚀 Describe Your Changes
## 🔗 Related Jira Ticket
* **Ticket Number:** [KAN-X]
* **Link:** [Paste Jira Ticket URL here]

## 📐 Architectural Alignment Check
- [ ] Code follows the established pattern for this repository (FastAPI Flat, Go Clean Arch, or .NET CQRS).
- [ ] No hardcoded configuration strings or secrets (verified environment properties / Vault injection points).
- [ ] Cross-cutting structural concerns (CORS, Global Error Contracts) align with the SHP Gateway guidelines.

## 🧪 Quality Assurance & Automation Matrix
### 1. Manual Testing Verified
- [ ] Local endpoint verification successful via Postman/cURL.
- [ ] Logs audited for proper error contract structures and tracking traces.

### 2. Automated Test Coverage
- [ ] Component unit tests executed locally and passing cleanly.
- [ ] BDD Cucumber / Cypress regression suites evaluated against code changes.
# Pull Request

## Summary

<!-- Describe what this pull request changes and why. -->

## Related Issue

<!-- Link to the issue, ticket, or requirement. -->

Fixes #

## Change Type

- [ ] Bug fix
- [ ] New API endpoint
- [ ] Business-rule update
- [ ] Database change
- [ ] Refactoring
- [ ] Documentation
- [ ] Testing or automation
- [ ] Docker or Jenkins configuration
- [ ] Security update
- [ ] Breaking change

## Changes Made

- 
- 
- 

## API Impact

- [ ] No API changes
- [ ] New endpoint
- [ ] Modified endpoint
- [ ] Removed endpoint
- [ ] Request or response schema changed
- [ ] Authentication or authorization changed
- [ ] Kong configuration changed
- [ ] Swagger/OpenAPI documentation changed

## Testing

- [ ] Unit tests
- [ ] API integration tests
- [ ] Contract/OpenAPI tests
- [ ] Database tests
- [ ] Kong gateway tests
- [ ] Docker Compose verification
- [ ] Jenkins pipeline verification
- [ ] Manual Swagger testing

### Test Evidence

<!-- Include commands, test names, screenshots, or Jenkins build links. -->

```powershell
pytest
```

## Security and Configuration

- [ ] No secrets committed
- [ ] Environment variables documented
- [ ] Authorization behavior reviewed
- [ ] Input validation reviewed
- [ ] Sensitive data is not exposed in Swagger
- [ ] Kong authentication and route policies reviewed
- [ ] CORS and rate-limit behavior verified
- [ ] Dependencies and Docker images reviewed for vulnerabilities

### Configuration Changes

<!-- List changed environment variables, database settings, Kong configuration,
     feature flags, or secret names. Do not include secret values. -->

- 

## Deployment Considerations

- [ ] Database migration required
- [ ] Gateway configuration update required
- [ ] Environment variables or secrets required
- [ ] Backward compatibility verified
- [ ] API contract changes documented
- [ ] Swagger/OpenAPI documentation updated
- [ ] Non-production deployment completed
- [ ] Health and smoke checks completed
- [ ] Rollback procedure documented
- [ ] Jenkins pipeline updated or validated

## Deployment or Rollback Notes

### Deployment steps

1. 
2. 
3. 

### Required configuration

- 

### Rollback steps

1. 
2. 
3. 

## Reviewer Checklist

- [ ] Code follows project conventions
- [ ] Tests cover the change and related edge cases
- [ ] API documentation is updated
- [ ] No unintended behavior changes
- [ ] No secrets or sensitive data were added
- [ ] Database changes are safe and reversible
- [ ] Docker image and Jenkins pipeline changes were validated
- [ ] Kong routing and security policies remain valid
- [ ] Breaking changes are clearly documented
- [ ] Deployment and rollback steps are clear