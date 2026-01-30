"""
Main entry point for the scanner application.
"""
from core.browser_engine import BrowserEngine
from core.evidence_collector import EvidenceCollector
from core.report_generator import ReportGenerator
from detectors.pd_detector import PDDetector
from detectors.ad_detector import ADDetector
from detectors.infra_detector import InfraDetector
from detectors.hidden_detector import HiddenDetector


def main():
    print("Starting scanner...")
    
    # Initialize components
    browser = BrowserEngine()
    collector = EvidenceCollector()
    reporter = ReportGenerator()
    
    # Initialize detectors
    pd_detector = PDDetector()
    ad_detector = ADDetector()
    infra_detector = InfraDetector()
    hidden_detector = HiddenDetector()
    
    # TODO: Implement scanning logic
    print("Scanner initialized successfully")
    

if __name__ == "__main__":
    main()