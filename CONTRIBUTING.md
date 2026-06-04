# Contributing to Data Pipeline for Retail Analytics

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/data-pipeline-retail-analytics.git`
3. Create a feature branch: `git checkout -b feature/your-feature`
4. Set up development environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Development Workflow

1. Make your changes
2. Run tests: `pytest tests/ -v`
3. Ensure all tests pass before submitting
4. Commit with clear, descriptive messages
5. Push to your fork
6. Submit a Pull Request

## Testing

- Write tests for new features
- Ensure all tests pass: `pytest tests/ -v`
- Maintain or improve code coverage
- Test with `pytest tests/ --cov=src --cov-report=html`

## Code Style

- Follow PEP 8 style guide
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and concise

## Reporting Issues

- Use GitHub Issues to report bugs
- Include:
  - Python version
  - Steps to reproduce
  - Expected vs actual behavior
  - Error messages/logs

## Pull Request Process

1. Update README.md with any new features
2. Add tests for changes
3. Ensure CI/CD checks pass
4. Request review from maintainers
5. Address feedback and update PR

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

Feel free to open an issue or contact the maintainers directly.
