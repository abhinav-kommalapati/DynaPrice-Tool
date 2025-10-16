"""
Condition Analyzer Module
Analyzes equipment condition and obsolescence based on year and condition indicators
"""

import re
import logging
from typing import Tuple

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ConditionAnalyzer:
    """Analyzes equipment condition and calculates obsolescence score"""
    
    def __init__(self):
        """Initialize ConditionAnalyzer with year thresholds"""
        
        # Year thresholds for obsolescence
        self.year_thresholds = {
            'high_obsolescence': 2000,  # < 2000
            'medium_obsolescence': 2015  # 2000-2015
        }
        
        # Obsolescence scores
        self.obsolescence_scores = {
            'high': 1.0,    # O = 1
            'medium': 0.5,  # O = 0.5
            'low': 0.0      # O = 0
        }
        
        # Condition keywords
        self.condition_keywords = {
            'good': ['good', 'excellent', 'mint', 'like new', 'perfect', 'working', 'operational'],
            'poor': ['rust', 'missing parts', 'damaged', 'broken', 'defective', 'faulty', 'worn', 'worn out', 'needs replacement', 'needs repair'],
            'fair': ['fair', 'decent', 'okay', 'functional', 'usable']
        }
    
    def analyze_condition(self, description: str) -> Tuple[str, int, str, float]:
        """
        Analyze equipment condition and obsolescence
        
        Args:
            description (str): Product description
            
        Returns:
            Tuple[str, int, str, float]: (condition, year, obsolescence_category, obsolescence_score)
        """
        # Extract year from description
        year = self._extract_year(description)
        
        # Determine condition from description
        condition = self._assess_condition(description)
        
        # Calculate obsolescence based on year and condition
        obsolescence_category, obsolescence_score = self._calculate_obsolescence(year, condition, description)
        
        logger.debug(f"Condition analyzed: {condition}, Year: {year}, Obsolescence: {obsolescence_category} (O={obsolescence_score})")
        
        return condition, year, obsolescence_category, obsolescence_score
    
    def _extract_year(self, description: str) -> int:
        """
        Extract year from product description
        
        Args:
            description (str): Product description
            
        Returns:
            int: Year (default to 2020 if not found)
        """
        description_lower = description.lower()
        
        # Look for year patterns
        year_patterns = [
            r'manufactured in (\d{4})',
            r'made in (\d{4})',
            r'year[:\s]*(\d{4})',
            r'(\d{4})\s*(?:model|version|edition)',
            r'(\d{4})\s*(?:truck|vehicle|equipment)',
            r'(\d{4})\s*(?:freightliner|caterpillar|atlas|yale)',
        ]
        
        for pattern in year_patterns:
            match = re.search(pattern, description_lower)
            if match:
                year = int(match.group(1))
                # Validate year range (reasonable equipment years)
                if 1950 <= year <= 2025:
                    return year
        
        # Fallback: estimate year based on equipment type and condition
        return self._estimate_year_from_context(description_lower)
    
    def _estimate_year_from_context(self, description: str) -> int:
        """
        Estimate year from context when not explicitly stated
        
        Args:
            description (str): Product description in lowercase
            
        Returns:
            int: Estimated year
        """
        # Look for modern technology indicators
        modern_indicators = ['digital', 'electronic', 'smart', 'advanced', 'modern', 'new', 'recent']
        if any(indicator in description for indicator in modern_indicators):
            return 2020  # Modern equipment
        
        # Look for older technology indicators
        older_indicators = ['analog', 'mechanical', 'manual', 'vintage', 'classic']
        if any(indicator in description for indicator in older_indicators):
            return 2005  # Older equipment
        
        # Equipment type hints
        if any(equipment in description for equipment in ['forklift', 'compressor', 'motor']):
            # These are common equipment types, assume mid-age
            return 2015
        
        # Default to mid-range year
        return 2010
    
    def _assess_condition(self, description: str) -> str:
        """
        Assess equipment condition from description
        
        Args:
            description (str): Product description
            
        Returns:
            str: Condition assessment
        """
        description_lower = description.lower()
        
        # Check for poor condition indicators
        poor_indicators = []
        for keyword in self.condition_keywords['poor']:
            if keyword in description_lower:
                poor_indicators.append(keyword)
        
        if poor_indicators:
            return f"Poor ({', '.join(poor_indicators[:2])})"
        
        # Check for good condition indicators
        good_indicators = []
        for keyword in self.condition_keywords['good']:
            if keyword in description_lower:
                good_indicators.append(keyword)
        
        if good_indicators:
            return f"Good ({', '.join(good_indicators[:2])})"
        
        # Check for fair condition indicators
        fair_indicators = []
        for keyword in self.condition_keywords['fair']:
            if keyword in description_lower:
                fair_indicators.append(keyword)
        
        if fair_indicators:
            return f"Fair ({', '.join(fair_indicators[:2])})"
        
        # Default condition based on age and equipment type
        return self._estimate_condition_from_context(description_lower)
    
    def _estimate_condition_from_context(self, description: str) -> str:
        """
        Estimate condition from context when not explicitly stated
        
        Args:
            description (str): Product description in lowercase
            
        Returns:
            str: Estimated condition
        """
        # If it's industrial equipment and no condition mentioned, assume fair
        if any(equipment in description for equipment in ['industrial', 'commercial', 'heavy']):
            return "Fair (industrial use)"
        
        # If it's electronic equipment, assume good unless stated otherwise
        if any(equipment in description for equipment in ['electronic', 'digital', 'controller']):
            return "Good (electronic)"
        
        # Default to fair condition
        return "Fair (unknown condition)"
    
    def _calculate_obsolescence(self, year: int, condition: str, description: str) -> Tuple[str, float]:
        """
        Calculate obsolescence score based on year and condition
        
        Args:
            year (int): Equipment year
            condition (str): Equipment condition
            
        Returns:
            Tuple[str, float]: (obsolescence_category, obsolescence_score)
        """
        description_lower = description.lower()
        
        # High obsolescence conditions
        if (year < self.year_thresholds['high_obsolescence'] or 
            'rust' in description_lower or 
            'missing parts' in description_lower or
            'damaged' in description_lower or
            'broken' in description_lower):
            return "High Obsolescence", self.obsolescence_scores['high']
        
        # Medium obsolescence conditions
        elif (self.year_thresholds['high_obsolescence'] <= year <= self.year_thresholds['medium_obsolescence'] or
              'worn' in description_lower or
              'needs replacement' in description_lower or
              'needs repair' in description_lower):
            return "Medium Obsolescence", self.obsolescence_scores['medium']
        
        # Low obsolescence conditions
        elif (year > self.year_thresholds['medium_obsolescence'] and 
              ('good' in condition.lower() or 'excellent' in condition.lower())):
            return "Low Obsolescence", self.obsolescence_scores['low']
        
        # Default to medium obsolescence
        else:
            return "Medium Obsolescence", self.obsolescence_scores['medium']
