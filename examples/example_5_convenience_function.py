"""Example 5: Using convenience compress function."""

from promptzip import compress

# Simple one-liner compression
prompt = """
This is a simple example showing how to use the convenience compress function
without creating a PromptZip instance. This is useful for quick one-off 
compressions. The function uses default compression strategies.
"""

# Use the convenience function
result = compress(prompt, return_stats=True)

print("="*60)
print("CONVENIENCE FUNCTION EXAMPLE")
print("="*60)
print(f"Original: {result['original_size']} chars")
print(f"Compressed: {result['compressed_size']} chars")
print(f"Saved: {result['original_size'] - result['compressed_size']} chars ({result['compression_ratio']:.2f}%)")
print(f"\nCompressed text:\n{result['compressed']}")

# You can also use it without statistics
result2 = compress(prompt)
print(f"\nJust the compressed text:\n{result2['compressed']}")
