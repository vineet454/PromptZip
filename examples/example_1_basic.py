"""Example 1: Basic prompt compression."""

from promptzip import PromptZip

# Initialize the compressor
compressor = PromptZip()

# Sample prompt that needs compression
sample_prompt = """
You are a very helpful and intelligent assistant. Your role is to help users 
with their coding problems. For example, you can help debug code, explain concepts, 
write scripts, etc. However, you should never help with unethical activities.

Important guidelines:
- Always be polite and respectful
- Provide clear explanations
- Give code examples when possible
- etc.

Contact: support@example.com
Website: https://example.com
"""

# Compress the prompt
result = compressor.compress(sample_prompt, return_stats=True, verbose=True)

print("\n" + "="*60)
print("COMPRESSION RESULT")
print("="*60)
print(f"\nOriginal prompt:\n{sample_prompt}")
print(f"\n{'-'*60}")
print(f"Compressed prompt:\n{result['compressed']}")
print(f"\n{'-'*60}")
print(f"Original size: {result['original_size']} characters")
print(f"Compressed size: {result['compressed_size']} characters")
print(f"Compression ratio: {result['compression_ratio']:.2f}%")
print(f"Characters saved: {result['original_size'] - result['compressed_size']}")
