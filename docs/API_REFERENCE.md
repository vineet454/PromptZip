# PromptZip API Reference

## Core Classes

### PromptZip

Main compression engine class.

```python
class PromptZip:
    def __init__(self):
        """Initialize with default strategies."""
    
    def compress(self, text: str, return_stats: bool = False, verbose: bool = False) -> Dict:
        """
        Compress a prompt.
        
        Args:
            text: Input prompt text
            return_stats: Include compression statistics in output
            verbose: Print compression progress
            
        Returns:
            Dictionary with keys:
            - 'compressed': Compressed text
            - 'original_size': Original text length
            - 'compressed_size': Compressed text length
            - 'compression_ratio': Percentage reduction
            - 'stats': (optional) Detailed statistics
        """
    
    def compress_batch(self, texts: List[str], return_stats: bool = False, verbose: bool = False) -> List[Dict]:
        """Compress multiple prompts."""
    
    def add_strategy(self, strategy: CompressionStrategy) -> None:
        """Add a compression strategy."""
    
    def remove_strategy(self, strategy_name: str) -> None:
        """Remove a strategy by class name."""
    
    def set_strategies(self, strategies: List[CompressionStrategy]) -> None:
        """Set specific strategies to use."""
    
    def get_compression_stats(self) -> Dict:
        """Get aggregate compression statistics."""
    
    def reset_history(self) -> None:
        """Clear compression history."""
```

## Compression Strategies

All strategies inherit from `CompressionStrategy` base class:

```python
from promptzip.strategies import (
    WhitespaceStrategy,
    URLRemovalStrategy,
    EmailRemovalStrategy,
    DecimalTruncationStrategy,
    RedundancyRemovalStrategy,
    AbbreviationStrategy,
    ContentCompressionStrategy,
    JSONCompressionStrategy,
)
```

### Strategy Classes

#### WhitespaceStrategy

```python
strategy = WhitespaceStrategy()
# Removes extra spaces and newlines
```

#### URLRemovalStrategy

```python
strategy = URLRemovalStrategy(replace_with="[URL]")
# replace_with: Replacement string for URLs
```

#### EmailRemovalStrategy

```python
strategy = EmailRemovalStrategy(replace_with="[EMAIL]")
# replace_with: Replacement string for emails
```

#### DecimalTruncationStrategy

```python
strategy = DecimalTruncationStrategy(decimal_places=2)
# decimal_places: Number of decimal places to keep
```

#### AbbreviationStrategy

```python
strategy = AbbreviationStrategy(custom_abbreviations=None)
# custom_abbreviations: Dict of custom abbreviation mappings
```

#### RedundancyRemovalStrategy

```python
strategy = RedundancyRemovalStrategy()
# Removes duplicate phrases and sentences
```

#### ContentCompressionStrategy

```python
strategy = ContentCompressionStrategy()
# Compresses structured content
```

#### JSONCompressionStrategy

```python
strategy = JSONCompressionStrategy()
# Minimizes JSON format
```

## Utility Functions

### Text Processing

```python
from promptzip.utils import (
    remove_extra_whitespace,
    get_word_frequency,
    find_repeated_patterns,
    truncate_decimal_numbers,
    remove_urls,
    remove_emails,
    extract_statistics,
)

# Remove extra whitespace
clean_text = remove_extra_whitespace(text)

# Get word frequencies
freq = get_word_frequency(text)  # Returns Dict[str, int]

# Find repeated patterns
patterns = find_repeated_patterns(text, min_length=3)  # Returns List[Tuple]

# Truncate decimals
truncated = truncate_decimal_numbers(text, decimal_places=2)

# Remove URLs
no_urls = remove_urls(text, replace_with="[URL]")

# Remove emails
no_emails = remove_emails(text, replace_with="[EMAIL]")

# Extract statistics
stats = extract_statistics(text)  # Returns Dict with text metrics
```

## Convenience Functions

```python
from promptzip import compress

# Quick compression using default strategies
result = compress(text, return_stats=False, verbose=False)
```

## Return Value Formats

### Compression Result

```python
{
    'compressed': str,           # Compressed text
    'original_size': int,        # Original character count
    'compressed_size': int,      # Compressed character count
    'compression_ratio': float,  # Percentage saved
    'stats': Dict (optional)     # Detailed statistics if return_stats=True
}
```

### Statistics

```python
{
    'original': {
        'total_characters': int,
        'total_words': int,
        'total_lines': int,
        'avg_word_length': float,
        'compression_potential': str
    },
    'compressed': {
        # Same structure as original
    },
    'time_taken': float,
    'strategies': List[str]
}
```

## Examples

### Basic Usage

```python
from promptzip import compress

result = compress("Your prompt here...")
print(result['compressed'])
```

### Advanced Usage

```python
from promptzip import PromptZip
from promptzip.strategies import WhitespaceStrategy, AbbreviationStrategy

compressor = PromptZip()
compressor.set_strategies([
    WhitespaceStrategy(),
    AbbreviationStrategy(),
])

result = compressor.compress("Your prompt...", return_stats=True, verbose=True)
```

---

See [README.md](../README.md) for more examples.
