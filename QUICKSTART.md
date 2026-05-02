# Quick Start Guide for PromptZip

## 60 Second Start

### Installation
```bash
pip install PromptZip
```

### Basic Usage
```python
from promptzip import compress

result = compress("Your long prompt with lots of unnecessary words...")
print(result['compressed'])
print(f"Saved: {result['compression_ratio']:.0f}%")
```

### 5 Minute Example

```python
from promptzip import PromptZip

compressor = PromptZip()

# Your long system prompt or user prompt
prompt = """
You are a very helpful and intelligent AI assistant.
Your role is, for example, to help with writing, coding, analysis, and more.
You should always be polite and respectful, etc.
For more information, visit https://example.com or email support@example.com
Accuracy: 99.9999%
"""

# Compress it
result = compressor.compress(prompt, verbose=True, return_stats=True)

print(result['compressed'])
```

### Key Methods

```python
from promptzip import PromptZip
from promptzip.strategies import AbbreviationStrategy, WhitespaceStrategy

compressor = PromptZip()

# 1. Simple compression
result = compressor.compress("Your text...")

# 2. With statistics
result = compressor.compress("Your text...", return_stats=True)

# 3. Verbose mode
result = compressor.compress("Your text...", verbose=True)

# 4. Custom strategies
compressor.set_strategies([
    WhitespaceStrategy(),
    AbbreviationStrategy()
])
result = compressor.compress("Your text...")

# 5. Batch processing
results = compressor.compress_batch([
    "First prompt...",
    "Second prompt...",
    "Third prompt..."
])

# 6. Get statistics
stats = compressor.get_compression_stats()
print(f"Average compression: {stats['average_ratio']:.1f}%")
```

## Common Patterns

### Pattern 1: API Cost Reduction

```python
from promptzip import PromptZip

compressor = PromptZip()

# Before sending to LLM API
prompt = "Your expensive long prompt..."
result = compressor.compress(prompt)
compressed_prompt = result['compressed']

# Use compressed_prompt with your API
# response = client.chat.completions.create(messages=[...], system=compressed_prompt)
```

### Pattern 2: Aggressive Compression

```python
from promptzip import PromptZip
from promptzip.strategies import (
    WhitespaceStrategy,
    URLRemovalStrategy,
    EmailRemovalStrategy,
    RedundancyRemovalStrategy,
    AbbreviationStrategy,
    DecimalTruncationStrategy,
)

compressor = PromptZip()
compressor.set_strategies([
    WhitespaceStrategy(),
    URLRemovalStrategy(),
    EmailRemovalStrategy(),
    DecimalTruncationStrategy(decimal_places=1),
    RedundancyRemovalStrategy(),
    AbbreviationStrategy(),
])

result = compressor.compress(prompt)
# More aggressive compression
```

### Pattern 3: Conservative Compression

```python
from promptzip import PromptZip
from promptzip.strategies import (
    WhitespaceStrategy,
    AbbreviationStrategy,
)

compressor = PromptZip()
compressor.set_strategies([
    WhitespaceStrategy(),
    AbbreviationStrategy(),
])

result = compressor.compress(prompt)
# Conservative, safe compression
```

### Pattern 4: Custom Abbreviations

```python
from promptzip import PromptZip
from promptzip.strategies import AbbreviationStrategy

compressor = PromptZip()

custom_abbrev = {
    'reinforcement learning': 'RL',
    'supervised learning': 'SL',
    'your domain specific phrase': 'ABBREV',
}

strategy = AbbreviationStrategy(custom_abbreviations=custom_abbrev)
compressor.set_strategies([strategy])

result = compressor.compress(prompt)
```

### Pattern 5: Multiple Prompts

```python
from promptzip import PromptZip

compressor = PromptZip()

prompts = [
    "System prompt...",
    "User 1 prompt...",
    "User 2 prompt...",
]

results = compressor.compress_batch(prompts, return_stats=True)

for i, res in enumerate(results):
    print(f"Prompt {i}: {res['compression_ratio']:.1f}% compression")
```

## Tips & Tricks

1. **Always test** - Verify compressed prompts still work for your use case
2. **Start conservative** - Use whitespace and abbreviations first
3. **Monitor output quality** - Track LLM response quality after compression
4. **Use batch** - For multiple prompts, use batch compression
5. **Create custom strategies** - For domain-specific needs
6. **Check statistics** - Use `return_stats=True` to understand compression

## Troubleshooting

### Issue: Compression doesn't work much

**Solution**: Try more aggressive strategies or check if your text has much whitespace

### Issue: Compressed text breaks functionality

**Solution**: Use more conservative strategies or remove specific strategies

### Issue: Too much compression

**Solution**: Reduce number of strategies or adjust parameters

## Next Steps

- Read [README.md](../README.md) for full documentation
- Check [examples/](../examples/) folder for more examples
- See [API_REFERENCE.md](../docs/API_REFERENCE.md) for detailed API docs
- Read [WHITEPAPER.md](../docs/WHITEPAPER.md) for technical details

## Getting Help

- **Issues**: Report bugs on [GitHub Issues](https://github.com/yourusername/PromptZip/issues)
- **Questions**: Start a [Discussion](https://github.com/yourusername/PromptZip/discussions)
- **Contributing**: See [CONTRIBUTING.md](../CONTRIBUTING.md)

---

Happy compressing! 🚀
