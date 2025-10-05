# Sample Python Library

A demonstration Python library showcasing a complete CI/CD pipeline with GitHub Actions.

## Features

- **Calculator**: Basic mathematical operations (add, subtract, multiply, divide, power)
- **Utilities**: Number formatting, input validation, prime number checking
- **Type Hints**: Full type annotation support
- **Comprehensive Testing**: Unit tests with pytest and coverage reporting
- **Code Quality**: Linting with flake8 and type checking with mypy
- **CI/CD Pipeline**: Automated testing, building, and publishing

## Installation

### From Test PyPI (for testing)

```bash
pip install --index-url https://test.pypi.org/simple/ sample-python-lib
```

### From Source

```bash
git clone https://github.com/yourusername/sample-python-lib.git
cd sample-python-lib
pip install -e .
```

## Usage

### Calculator

```python
from sample_python_lib import Calculator

# Create a calculator instance
calc = Calculator()

# Basic operations
result = calc.add(5, 3)        # 8
result = calc.subtract(10, 4)  # 6
result = calc.multiply(3, 7)   # 21
result = calc.divide(15, 3)    # 5.0
result = calc.power(2, 8)      # 256

# View calculation history
print(calc.get_history())
# ['5 + 3 = 8', '10 - 4 = 6', '3 * 7 = 21', '15 / 3 = 5.0', '2 ^ 8 = 256']

# Clear history
calc.clear_history()
```

### Utilities

```python
from sample_python_lib import format_number, validate_input, is_prime

# Format numbers
formatted = format_number(3.14159, 2)  # "3.14"

# Validate and convert input
number = validate_input("42")          # 42
number = validate_input("3.14")        # 3.14

# Check if number is prime
is_prime(17)  # True
is_prime(15)  # False
```

## Development

### Prerequisites

- Python 3.8+
- pip
- git

### Setup Development Environment

1. Clone the repository:
```bash
git clone https://github.com/yourusername/sample-python-lib.git
cd sample-python-lib
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
pip install -r requirements-dev.txt
```

### Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_calculator.py
```

### Code Quality

```bash
# Lint with flake8
flake8 .

# Type checking with mypy
mypy src/

# Format code with black
black src/ tests/
```

## CI/CD Pipeline

This project includes a comprehensive GitHub Actions CI/CD pipeline that:

### On Every Push/PR:
1. **Linting**: Runs flake8 for code style checking
2. **Type Checking**: Runs mypy for static type analysis
3. **Testing**: Runs pytest with coverage across Python 3.8-3.11
4. **Security Scanning**: Runs safety and bandit for security checks

### On Push to Main:
1. **Build**: Creates source distribution and wheel
2. **Publish**: Automatically publishes to Test PyPI
3. **Verification**: Tests installation from Test PyPI

### Pipeline Features:
- **Matrix Testing**: Tests across multiple Python versions
- **Caching**: Caches pip dependencies for faster builds
- **Artifacts**: Uploads test results and coverage reports
- **Security**: Includes security scanning and dependency checking
- **Quality Gates**: Fails if linting, type checking, or tests fail

## GitHub Secrets Setup

To enable automatic publishing to Test PyPI, add the following secrets to your GitHub repository:

1. Go to your repository settings
2. Navigate to "Secrets and variables" → "Actions"
3. Add a new repository secret:
   - **Name**: `TEST_PYPI_API_TOKEN`
   - **Value**: Your Test PyPI API token

### Getting a Test PyPI API Token:

1. Go to [Test PyPI](https://test.pypi.org/)
2. Create an account or log in
3. Go to Account Settings → API tokens
4. Create a new token with scope "Entire account (all projects)"
5. Copy the token and add it to your GitHub secrets

## Project Structure

```
sample-python-lib/
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # GitHub Actions workflow
├── src/
│   └── sample_python_lib/
│       ├── __init__.py        # Package initialization
│       ├── calculator.py      # Calculator class
│       └── utils.py           # Utility functions
├── tests/
│   ├── __init__.py
│   ├── test_calculator.py     # Calculator tests
│   ├── test_utils.py          # Utility function tests
│   └── test_integration.py    # Integration tests
├── .flake8                    # Flake8 configuration
├── .gitignore                 # Git ignore rules
├── pyproject.toml             # Project configuration
├── requirements.txt           # Production dependencies
├── requirements-dev.txt       # Development dependencies
├── setup.py                   # Package setup
└── README.md                  # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and linting (`pytest && flake8 .`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- This project demonstrates best practices for Python library development
- CI/CD pipeline inspired by modern DevOps practices
- Testing strategies based on pytest best practices
