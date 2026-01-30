#!/usr/bin/env python3
"""
Test script for config_loader module
"""

from config_loader import load_config, validate_config, Config

def main():
    print("Testing config_loader module...")
    
    # Test loading configuration from YAML
    try:
        config = load_config('sample_config.yaml')
        print(f"✓ Successfully loaded config from sample_config.yaml")
        print(f"  URL: {config.url}")
        print(f"  Max pages: {config.max_pages}")
        print(f"  Browser type: {config.browser_type}")
        print(f"  Contexts: {config.contexts}")
        print(f"  Output format: {config.output_format}")
    except Exception as e:
        print(f"✗ Error loading config: {e}")
        return
    
    # Test validation
    try:
        is_valid = validate_config(config)
        print(f"✓ Config validation result: {is_valid}")
    except Exception as e:
        print(f"✗ Error validating config: {e}")
        return
    
    # Test creating a config programmatically
    try:
        programmatic_config = Config(
            url="https://test-site.com",
            max_pages=10,
            browser_type="firefox",
            contexts=["clean", "geo-EU"]
        )
        print(f"✓ Successfully created programmatic config")
        print(f"  URL: {programmatic_config.url}")
        print(f"  Max pages: {programmatic_config.max_pages}")
        print(f"  Browser type: {programmatic_config.browser_type}")
        print(f"  Contexts: {programmatic_config.contexts}")
    except Exception as e:
        print(f"✗ Error creating programmatic config: {e}")
        return
    
    # Test validation of programmatic config
    try:
        is_valid = validate_config(programmatic_config)
        print(f"✓ Programmatic config validation result: {is_valid}")
    except Exception as e:
        print(f"✗ Error validating programmatic config: {e}")
        return

    # Test error case - invalid browser type
    try:
        bad_config = Config(
            url="https://test-site.com",
            browser_type="invalid_browser"
        )
        print(f"✗ Should have failed with invalid browser type")
    except ValueError as e:
        print(f"✓ Correctly caught validation error: {e}")

    # Test error case - missing URL (this will cause TypeError since url is a required field)
    try:
        bad_config = Config(url="", max_pages=10)  # Empty URL should fail validation
        print(f"✗ Should have failed with missing URL")
    except ValueError as e:
        print(f"✓ Correctly caught validation error: {e}")

if __name__ == "__main__":
    main()