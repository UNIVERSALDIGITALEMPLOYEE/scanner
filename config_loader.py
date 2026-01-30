from dataclasses import dataclass
from typing import Optional, List
import yaml
from pathlib import Path


@dataclass
class Config:
    """Configuration data class with validation."""
    
    # Basic scan settings
    url: str
    max_pages: int = 10
    delay_between_requests: float = 1.0
    
    # Browser settings
    browser_type: str = "chromium"  # chromium, firefox, webkit
    headless: bool = True
    viewport_width: int = 1920
    viewport_height: int = 1080
    mobile_emulation: bool = False
    
    # Context settings
    contexts: List[str] = None  # clean, persistent, logged, mobile, geo-RU, geo-EU, geo-US
    
    # Network inspection settings
    capture_network_traffic: bool = True
    capture_cookies: bool = True
    capture_storage: bool = True
    capture_fingerprints: bool = True
    
    # Legal document settings
    check_legal_documents: bool = True
    ai_analysis_enabled: bool = True
    
    # Output settings
    output_format: str = "json"  # json, pdf, html
    output_path: str = "./reports"
    
    # Advanced settings
    enable_ai_behavioral_scanning: bool = True
    enable_cross_border_detection: bool = True
    enable_advertising_law_check: bool = True
    enable_infrastructure_security: bool = True
    
    def __post_init__(self):
        """Validate configuration after initialization."""
        if not self.url:
            raise ValueError("URL is required")
        
        if self.max_pages <= 0:
            raise ValueError("max_pages must be greater than 0")
        
        if self.delay_between_requests < 0:
            raise ValueError("delay_between_requests must be non-negative")
        
        if self.browser_type not in ["chromium", "firefox", "webkit"]:
            raise ValueError(f"Invalid browser_type: {self.browser_type}. Must be one of: chromium, firefox, webkit")
        
        if self.contexts is None:
            self.contexts = ["clean", "persistent"]
        
        valid_contexts = {"clean", "persistent", "logged", "mobile", "geo-RU", "geo-EU", "geo-US"}
        for context in self.contexts:
            if context not in valid_contexts:
                raise ValueError(f"Invalid context: {context}. Must be one of: {', '.join(valid_contexts)}")
        
        if self.output_format not in ["json", "pdf", "html"]:
            raise ValueError(f"Invalid output_format: {self.output_format}. Must be one of: json, pdf, html")


def load_config(config_path: str) -> Config:
    """
    Load configuration from YAML file.
    
    Args:
        config_path: Path to the YAML configuration file
        
    Returns:
        Config: Validated configuration object
    """
    config_file = Path(config_path)
    
    if not config_file.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
    
    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            yaml_data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        raise ValueError(f"Error parsing YAML file: {e}")
    
    if not isinstance(yaml_data, dict):
        raise ValueError("YAML file must contain a dictionary at the root level")
    
    # Create config object with provided values, using defaults for missing ones
    config_dict = {}
    
    # Required fields
    if 'url' not in yaml_data:
        raise ValueError("Missing required field: 'url'")
    config_dict['url'] = yaml_data['url']
    
    # Optional fields with defaults
    optional_fields = [
        'max_pages', 'delay_between_requests', 'browser_type', 'headless',
        'viewport_width', 'viewport_height', 'mobile_emulation', 'contexts',
        'capture_network_traffic', 'capture_cookies', 'capture_storage',
        'capture_fingerprints', 'check_legal_documents', 'ai_analysis_enabled',
        'output_format', 'output_path', 'enable_ai_behavioral_scanning',
        'enable_cross_border_detection', 'enable_advertising_law_check',
        'enable_infrastructure_security'
    ]
    
    for field in optional_fields:
        if field in yaml_data:
            config_dict[field] = yaml_data[field]
    
    try:
        return Config(**config_dict)
    except TypeError as e:
        raise ValueError(f"Invalid configuration field: {e}")


def validate_config(config: Config) -> bool:
    """
    Validate configuration object.
    
    Args:
        config: Configuration object to validate
        
    Returns:
        bool: True if valid
    """
    try:
        # The validation happens in __post_init__, so we just call it again
        # to trigger validation
        config.__post_init__()
        return True
    except (ValueError, AttributeError):
        return False