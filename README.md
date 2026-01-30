# Russian Federation Compliance Scanner - Configuration Loader

## Overview

This project implements a comprehensive compliance scanner for detecting legal and technical violations related to Russian legislation (152-ФЗ, 38-ФЗ, etc.). The `config_loader.py` module provides a robust configuration management system using YAML files and dataclasses.

## Features

- **YAML Configuration Loading**: Load configurations from human-readable YAML files
- **Dataclass Validation**: Strong typing with automatic validation using dataclasses
- **Comprehensive Settings**: Support for all scanning aspects including:
  - Browser automation settings
  - Context management (clean, persistent, geo-specific)
  - Network traffic inspection
  - Legal document analysis
  - Output formatting options

## Configuration Schema

### Required Fields
- `url`: Target website URL to scan

### Optional Fields
- `max_pages`: Maximum number of pages to scan (default: 10)
- `delay_between_requests`: Delay between requests in seconds (default: 1.0)
- `browser_type`: Browser engine to use (chromium, firefox, webkit) (default: chromium)
- `headless`: Run browser in headless mode (default: True)
- `viewport_width`, `viewport_height`: Browser window dimensions (default: 1920x1080)
- `mobile_emulation`: Enable mobile device emulation (default: False)
- `contexts`: List of contexts to scan (default: ["clean", "persistent"])
- `capture_network_traffic`: Enable network traffic capture (default: True)
- `capture_cookies`: Enable cookie tracking (default: True)
- `capture_storage`: Enable local/session storage tracking (default: True)
- `capture_fingerprints`: Enable fingerprinting detection (default: True)
- `check_legal_documents`: Enable legal document analysis (default: True)
- `ai_analysis_enabled`: Enable AI-powered analysis (default: True)
- `output_format`: Output format (json, pdf, html) (default: json)
- `output_path`: Directory for output reports (default: "./reports")

## Usage

### Loading Configuration from YAML

```python
from config_loader import load_config

config = load_config('scanner_config.yaml')
print(config.url)  # Access configuration values
print(config.max_pages)
```

### Creating Configuration Programmatically

```python
from config_loader import Config

config = Config(
    url="https://example.com",
    max_pages=20,
    browser_type="firefox",
    contexts=["clean", "persistent", "geo-RU"]
)
```

## Example Configuration File

See `sample_config.yaml` for a complete example.

## Validation

The configuration loader includes comprehensive validation:
- Required fields checking
- Value range validation
- Enum value validation
- Type checking

Any invalid configuration will raise appropriate exceptions with descriptive error messages.