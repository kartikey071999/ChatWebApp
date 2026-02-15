# GitHub Actions Workflows

This directory contains the CI/CD workflows for the ChatWebApp project.

## Available Workflows

### ci.yml - CI Pipeline
**Triggers**: 
- Every push to any branch
- Pull requests to main/master

**Jobs**:
1. **backend-lint** - Python code quality (flake8, black, isort)
2. **backend-test** - Import verification and smoke tests
3. **frontend-lint** - TypeScript/JavaScript linting (ESLint)
4. **frontend-build** - Production build with type checking
5. **integration-test** - Server health and integration checks
6. **summary** - Consolidated status report

**Duration**: ~3-5 minutes (parallel execution)

**Required Secrets**: None (all dependencies installed during workflow)

## Workflow Diagram

```
Push to any branch
        |
        v
    Trigger CI
        |
        +------------------+------------------+
        |                                     |
   backend-lint                         frontend-lint
        |                                     |
   backend-test                         frontend-build
        |                                     |
        +------------------+------------------+
                           |
                   integration-test
                           |
                        summary
                           |
                    ✅ Success / ❌ Failure
```

## Local Testing

Before pushing, you can run the same checks locally:

**Backend**:
```bash
cd backend
flake8 .
black --check .
isort --check-only .
python -c "from backend.app import app; print('✓')"
```

**Frontend**:
```bash
cd frontend
npm run lint
npm run build
```

## Adding New Workflows

1. Create a new `.yml` file in this directory
2. Follow GitHub Actions syntax
3. Test locally if possible
4. Document in this README

## References

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Python CI Best Practices](https://docs.python.org/3/library/unittest.html)
- [Node.js CI Best Practices](https://docs.npmjs.com/cli/v7/using-npm/scripts)
