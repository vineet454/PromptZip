# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2024-05-02

### Added

- Initial release of PromptZip
- Core compression engine with multiple strategies
- WhitespaceStrategy: Remove unnecessary whitespace
- URLRemovalStrategy: Remove or replace URLs
- EmailRemovalStrategy: Remove or replace emails
- DecimalTruncationStrategy: Intelligently truncate decimal numbers
- RedundancyRemovalStrategy: Remove duplicate phrases
- AbbreviationStrategy: Convert common phrases to abbreviations
- ContentCompressionStrategy: Compress content structure
- JSONCompressionStrategy: Minimize JSON format
- Batch compression support
- Compression statistics and tracking
- Comprehensive test suite
- Documentation and examples
- MIT License

### Features

- Zero external dependencies
- Works 100% offline
- Customizable compression strategies
- Support for custom strategies
- Fast compression (< 1ms for typical prompts)
- Compression ratio tracking
- Verbose mode for debugging
- Statistics extraction from prompts

## [Unreleased]

### Planned Features

- Multi-language support
- Semantic compression using linguistic analysis
- CLI tool for command-line usage
- Web interface for online compression
- Integration with LangChain and other LLM libraries
- Performance benchmarking suite
- Advanced metrics and analytics
- More compression strategies
- Cache compression results
- Stream compression for large files
