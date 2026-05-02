# Installation Guide

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Installation Methods

### 1. From PyPI (Recommended)

Once the package is published to PyPI:

```bash
pip install PromptZip
```

### 2. From GitHub

Clone the repository and install in development mode:

```bash
git clone https://github.com/yourusername/PromptZip.git
cd PromptZip
pip install -e .
```

### 3. From Source Distribution

```bash
# Build the package
python setup.py sdist bdist_wheel

# Install the wheel
pip install dist/PromptZip-0.1.0-py3-none-any.whl
```

### 4. Offline Installation

If you need to install in an environment without internet:

1. Download the wheel on a machine with internet
2. Transfer the wheel file to the target machine
3. Install locally:

```bash
pip install PromptZip-0.1.0-py3-none-any.whl
```

## Verification

Verify the installation:

```python
import promptzip
print(promptzip.__version__)

# Try a quick compression
from promptzip import compress
result = compress("Your test prompt here...")
print(result['compressed'])
```

## Troubleshooting

### Issue: Command not found

**Solution**: Make sure Python is in your PATH and pip is installed correctly.

```bash
python -m pip install PromptZip
```

### Issue: Permission denied

**Solution**: Use `--user` flag:

```bash
pip install --user PromptZip
```

### Issue: ImportError

**Solution**: Verify the package is installed:

```bash
pip show PromptZip
```

## Next Steps

- Check out [examples/](../examples/) folder for usage examples
- Read [../README.md](../README.md) for detailed documentation
- Explore [WHITEPAPER.md](WHITEPAPER.md) for technical details
