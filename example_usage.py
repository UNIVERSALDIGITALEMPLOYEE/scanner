#!/usr/bin/env python3
"""
Example usage of the config_loader module for the Russian Federation scanner
"""

from config_loader import load_config, Config

def main():
    print("=== Russian Federation Scanner - Configuration Example ===\n")
    
    # Example 1: Loading from YAML file
    print("1. Loading configuration from YAML file:")
    config = load_config('sample_config.yaml')
    print(f"   Target URL: {config.url}")
    print(f"   Max pages to scan: {config.max_pages}")
    print(f"   Browser type: {config.browser_type}")
    print(f"   Headless mode: {config.headless}")
    print(f"   Enabled contexts: {', '.join(config.contexts)}")
    print()
    
    # Example 2: Creating configuration programmatically
    print("2. Creating configuration programmatically:")
    custom_config = Config(
        url="https://target-website-to-scan.com",
        max_pages=20,
        browser_type="firefox",
        headless=False,
        mobile_emulation=True,
        contexts=["clean", "persistent", "geo-RU", "geo-EU"],
        capture_network_traffic=True,
        capture_cookies=True,
        capture_storage=True,
        check_legal_documents=True,
        output_format="pdf",
        output_path="./compliance_reports"
    )
    print(f"   Target URL: {custom_config.url}")
    print(f"   Max pages: {custom_config.max_pages}")
    print(f"   Browser type: {custom_config.browser_type}")
    print(f"   Mobile emulation: {custom_config.mobile_emulation}")
    print(f"   Capture network traffic: {custom_config.capture_network_traffic}")
    print(f"   Output format: {custom_config.output_format}")
    print()
    
    # Example 3: Accessing specific configuration values as requested
    print("3. Accessing specific configuration values:")
    print(f"   config.url: {config.url}")
    print(f"   config.max_pages: {config.max_pages}")
    print(f"   config.browser_type: {config.browser_type}")
    print(f"   config.contexts: {config.contexts}")
    print()
    
    print("Configuration loaded successfully! Ready to start scanning for legal and technical violations.")

if __name__ == "__main__":
    main()