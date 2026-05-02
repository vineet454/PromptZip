"""Example 2: Custom compression strategies."""

from promptzip import PromptZip
from promptzip.strategies import (
    WhitespaceStrategy,
    URLRemovalStrategy,
    AbbreviationStrategy,
    DecimalTruncationStrategy,
)

# Create a compressor with specific strategies
compressor = PromptZip()

# Define custom strategies
custom_strategies = [
    WhitespaceStrategy(),  # Remove extra whitespace
    URLRemovalStrategy(replace_with=""),  # Remove URLs completely
    AbbreviationStrategy(),  # Apply common abbreviations
    DecimalTruncationStrategy(decimal_places=1),  # Truncate decimals
]

# Set the strategies
compressor.set_strategies(custom_strategies)

# Test text with various elements
test_text = """
Visit https://www.example.com for more information about our 
machine learning and artificial intelligence services. 
We provide professional training and consulting services. 
For example, our AI models achieve 99.9999 accuracy rates. 
Contact us at info@company.com or call today, etc.
"""

print("="*60)
print("CUSTOM STRATEGIES EXAMPLE")
print("="*60)

result = compressor.compress(test_text, verbose=True)

print(f"\nOriginal:\n{test_text}")
print(f"\n{'-'*60}")
print(f"Compressed:\n{result['compressed']}")
print(f"\n{'-'*60}")
print(f"Reduction: {result['compression_ratio']:.2f}%")
