"""
Evidence collector module for storing scan results.
"""
class EvidenceCollector:
    def __init__(self):
        self.evidence = []
    
    def add_evidence(self, item):
        """Add evidence item to collection."""
        self.evidence.append(item)
    
    def get_evidence(self):
        """Get all collected evidence."""
        return self.evidence