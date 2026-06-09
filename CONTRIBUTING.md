# Contributing to Disrupt CLI

Thank you for your interest in contributing to the Disrupt CLI!

## Development Setup

### Prerequisites

- Python 3.13 or higher
- [uv](https://github.com/astral-sh/uv) package manager

### Getting Started

1. Clone the repository:
```bash
git clone <repo-url>
cd disrupt
```

2. Install dependencies:
```bash
uv sync
```

3. Run the CLI in development mode:
```bash
uv run disrupt --help
```

## Project Structure

```
disrupt/
├── src/disrupt/          # Main package
│   ├── __init__.py       # Package exports
│   ├── api.py            # API client
│   └── cli.py            # CLI commands
├── examples/             # Example files and scripts
├── docs/                 # Documentation
├── tests/                # Test files (TBD)
├── pyproject.toml        # Project configuration
└── README.md             # Main documentation
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints for all function parameters and return values
- Keep functions focused and single-purpose
- Write clear docstrings

### Type Hints

All code should include type hints:

```python
def create_disruption(
    self, cluster_id: str, disruption_spec: dict[str, Any]
) -> dict[str, Any]:
    """Create a disruption."""
    ...
```

### Docstrings

Use Google-style docstrings:

```python
def list_nodes(self, cluster_id: str) -> dict[str, Any]:
    """List all nodes in a cluster.

    Args:
        cluster_id: The cluster ID

    Returns:
        Dictionary containing node information

    Raises:
        DisruptionAPIError: If the API request fails
    """
```

## Testing

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=disrupt
```

### Writing Tests

- Place tests in the `tests/` directory
- Name test files `test_*.py`
- Use descriptive test names

Example:

```python
def test_list_nodes_success():
    """Test listing nodes returns expected format."""
    ...
```

## Making Changes

1. Create a new branch:
```bash
git checkout -b feature/your-feature-name
```

2. Make your changes

3. Test your changes:
```bash
uv run disrupt --help
uv run pytest  # when tests are available
```

4. Commit with a clear message:
```bash
git commit -m "Add feature: description of what you added"
```

5. Push and create a pull request

## Commit Message Guidelines

- Use the imperative mood ("Add feature" not "Added feature")
- Start with a verb (Add, Fix, Update, Remove, etc.)
- Keep the first line under 72 characters
- Add details in the body if needed

Examples:
- `Add support for multi-region disruptions`
- `Fix error handling in clear command`
- `Update API client timeout to 60 seconds`

## Pull Request Process

1. Update documentation if needed (README, CHANGELOG, etc.)
2. Add tests for new features
3. Ensure all tests pass
4. Update the CHANGELOG.md with your changes
5. Request review from maintainers

## Areas for Contribution

### High Priority

- Add comprehensive test suite
- Add support for Python 3.11 and 3.12
- Implement retry logic for API calls
- Add verbose/debug mode
- Improve error messages

### Medium Priority

- Add shell completion (bash, zsh, fish)
- Add configuration file support (~/.disrupt/config.yaml)
- Add support for multiple clusters in one command
- Add dry-run mode

### Documentation

- Add more examples
- Create video tutorial
- Add troubleshooting guide
- Translate documentation

## Questions?

Feel free to open an issue for:
- Bug reports
- Feature requests
- Questions about the code
- Suggestions for improvements

## License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT).
