"""Example 3: Creating custom compression strategies."""

from promptzip import PromptZip
from promptzip.strategies import CompressionStrategy


class RemoveExclamations(CompressionStrategy):
    """Remove exclamation marks to reduce prompt size."""
    
    def compress(self, text: str) -> str:
        return text.replace("!", "")


class RemoveQuestionMarks(CompressionStrategy):
    """Remove question marks to reduce prompt size."""
    
    def compress(self, text: str) -> str:
        return text.replace("?", "")


class ReplaceVeryWith(CompressionStrategy):
    """Replace 'very' with shorter alternatives."""
    
    def compress(self, text: str) -> str:
        import re
        return re.sub(r'\bvery\s+', '', text, flags=re.IGNORECASE)


# Create compressor with custom strategies
compressor = PromptZip()
compressor.set_strategies([
    RemoveExclamations(),
    RemoveQuestionMarks(),
    ReplaceVeryWith(),
])

test_text = """
This is very important! Do you understand? Yes, this is very critical stuff. 
Why is this very necessary? Because it's very essential!
"""

print("="*60)
print("CUSTOM STRATEGY EXAMPLE")
print("="*60)
print(f"Original:\n{test_text}")

result = compressor.compress(test_text, verbose=True)

print(f"\nCompressed:\n{result['compressed']}")
print(f"\nReduction: {result['compression_ratio']:.2f}%")
