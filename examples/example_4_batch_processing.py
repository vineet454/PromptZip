"""Example 4: Batch processing multiple prompts."""

from promptzip import PromptZip

compressor = PromptZip()

# Multiple prompts to compress
prompts = [
    """
    Please write a Python function that calculates the factorial of a number.
    For example, the factorial of 5 is 5 * 4 * 3 * 2 * 1 = 120. 
    The function should handle edge cases like negative numbers, etc.
    """,
    
    """
    Explain the concept of machine learning in simple terms.
    Machine learning is basically when computers learn from data instead of 
    being explicitly programmed. For instance, spam detection systems use 
    machine learning to learn what spam looks like, and so on.
    """,
    
    """
    What are the best practices for REST API design?
    REST APIs should follow certain conventions like using HTTP methods properly,
    e.g., GET for retrieval, POST for creation, etc. Additionally, proper error 
    handling is very important for API stability and user experience.
    """
]

print("="*60)
print("BATCH COMPRESSION EXAMPLE")
print("="*60)

# Compress all prompts in batch
results = compressor.compress_batch(prompts, return_stats=True)

# Display results
for i, (original, result) in enumerate(zip(prompts, results)):
    print(f"\n--- Prompt {i+1} ---")
    print(f"Original size: {result['original_size']} chars")
    print(f"Compressed size: {result['compressed_size']} chars")
    print(f"Reduction: {result['compression_ratio']:.2f}%")
    print(f"\nOriginal:\n{original[:100]}...")
    print(f"\nCompressed:\n{result['compressed'][:100]}...")

# Get aggregate statistics
print(f"\n{'-'*60}")
stats = compressor.get_compression_stats()
print(f"\nAggregate Statistics:")
print(f"Total prompts compressed: {stats['total_compressions']}")
print(f"Average compression ratio: {stats['average_ratio']:.2f}%")
print(f"Total original size: {stats['total_original_size']} chars")
print(f"Total compressed size: {stats['total_compressed_size']} chars")
print(f"Total time: {stats['total_time']:.4f} seconds")
print(f"Average time per prompt: {stats['average_time']:.4f} seconds")
