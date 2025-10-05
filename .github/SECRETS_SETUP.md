# GitHub Secrets Setup Guide

This document explains how to set up the required GitHub secrets for the CI/CD pipeline to work properly.

## Required Secrets

### TEST_PYPI_API_TOKEN

This secret is required for automatically publishing packages to Test PyPI when code is pushed to the main branch.

#### How to Get a Test PyPI API Token:

1. **Create a Test PyPI Account** (if you don't have one):
   - Go to [https://test.pypi.org/](https://test.pypi.org/)
   - Click "Register" and create an account
   - Verify your email address

2. **Generate an API Token**:
   - Log in to Test PyPI
   - Go to Account Settings → API tokens
   - Click "Add API token"
   - Give it a name (e.g., "GitHub Actions CI/CD")
   - Select scope: "Entire account (all projects)" (recommended)
   - Click "Add token"
   - **Copy the token immediately** (you won't be able to see it again)

3. **Add the Secret to GitHub**:
   - Go to your GitHub repository
   - Click on "Settings" tab
   - In the left sidebar, click "Secrets and variables" → "Actions"
   - Click "New repository secret"
   - Name: `TEST_PYPI_API_TOKEN`
   - Value: Paste your Test PyPI API token
   - Click "Add secret"

## Optional Secrets

### CODECOV_TOKEN (Optional)

If you want to upload coverage reports to Codecov:

1. Go to [https://codecov.io/](https://codecov.io/)
2. Sign in with your GitHub account
3. Add your repository
4. Get the upload token from the repository settings
5. Add it as a GitHub secret named `CODECOV_TOKEN`

## Verifying Setup

Once you've added the secrets:

1. Push a commit to the `main` branch
2. Go to the "Actions" tab in your GitHub repository
3. You should see the CI/CD pipeline running
4. The pipeline should complete successfully and publish to Test PyPI

## Troubleshooting

### Common Issues:

1. **"Invalid credentials" error**:
   - Double-check the API token is correct
   - Ensure the token has the right scope
   - Make sure the secret name is exactly `TEST_PYPI_API_TOKEN`

2. **"Package already exists" error**:
   - Test PyPI doesn't allow overwriting existing versions
   - Increment the version number in `setup.py` and try again

3. **Pipeline not running**:
   - Check that the workflow file is in `.github/workflows/`
   - Ensure the file has a `.yml` or `.yaml` extension
   - Verify the branch name matches the trigger in the workflow

### Getting Help:

- Check the GitHub Actions logs for detailed error messages
- Review the Test PyPI documentation for API token issues
- Ensure your package name is unique on Test PyPI
