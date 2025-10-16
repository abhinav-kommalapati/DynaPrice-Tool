"""
Storage Cost Calculator Module
Calculates storage costs based on weight/volume
"""

import re
import logging
from typing import Tuple

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class StorageCalculator:
    """Calculates storage costs based on equipment weight and size"""
    
    def __init__(self):
        """Initialize StorageCalculator with weight thresholds"""
        
        # Weight thresholds for storage categorization
        self.weight_thresholds = {
            'very_bulky': 10000,  # > 10,000 lbs
            'medium': 2000,       # 2,000 - 10,000 lbs
            'low': 2000           # < 2,000 lbs
        }
        
        # Storage cost scores
        self.storage_scores = {
            'very_bulky': 1.0,    # S = 1
            'medium': 0.5,        # S = 0.5
            'low': 0.1            # S = 0.1
        }
    
    def calculate_storage_cost(self, description: str) -> Tuple[str, float, float]:
        """
        Calculate storage cost based on weight extracted from description
        
        Args:
            description (str): Product description
            
        Returns:
            Tuple[str, float, float]: (storage_category, weight_lbs, storage_score)
        """
        # Extract weight from description
        weight_lbs = self._extract_weight(description)
        
        # Determine storage category based on weight
        if weight_lbs > self.weight_thresholds['very_bulky']:
            storage_category = "Very Bulky"
            storage_score = self.storage_scores['very_bulky']
        elif weight_lbs >= self.weight_thresholds['medium']:
            storage_category = "Medium"
            storage_score = self.storage_scores['medium']
        else:
            storage_category = "Low"
            storage_score = self.storage_scores['low']
        
        logger.debug(f"Storage calculated: {storage_category} ({weight_lbs:,.0f} lbs, S={storage_score})")
        
        return storage_category, weight_lbs, storage_score
    
    def _extract_weight(self, description: str) -> float:
        """
        Extract weight from product description
        
        Args:
            description (str): Product description
            
        Returns:
            float: Weight in pounds
        """
        description_lower = description.lower()
        
        # Look for weight patterns
        weight_patterns = [
            r'(\d{1,4}(?:,\d{3})*)\s*(?:lb|lbs|pound|pounds)',
            r'(\d{1,4}(?:,\d{3})*)\s*(?:kg|kilogram|kilograms)',
            r'weight[:\s]*(\d{1,4}(?:,\d{3})*)\s*(?:lb|lbs|kg)?',
            r'(\d{1,4}(?:,\d{3})*)\s*(?:lb|lbs).*weight',
            r'truck weight[:\s]*(\d{1,4}(?:,\d{3})*)\s*(?:kg|lb)',
            r'tare weight[:\s]*(\d{1,4}(?:,\d{3})*)\s*(?:lb|lbs)',
        ]
        
        for pattern in weight_patterns:
            match = re.search(pattern, description_lower)
            if match:
                weight_value = float(match.group(1).replace(',', ''))
                
                # Convert kg to lbs if needed
                if 'kg' in match.group(0).lower():
                    weight_value *= 2.20462  # Convert kg to lbs
                
                return weight_value
        
        # Fallback: estimate weight based on equipment type and size indicators
        return self._estimate_weight_from_description(description_lower)
    
    def _estimate_weight_from_description(self, description: str) -> float:
        """
        Estimate weight from description when not explicitly stated
        
        Args:
            description (str): Product description in lowercase
            
        Returns:
            float: Estimated weight in pounds
        """
        # Heavy equipment indicators
        if any(indicator in description for indicator in ['truck', 'excavator', 'loader', 'crane', 'bulldozer']):
            if 'large' in description or 'heavy' in description:
                return 25000  # Very heavy equipment
            else:
                return 15000  # Standard heavy equipment
        
        # Medium equipment
        elif any(indicator in description for indicator in ['forklift', 'compressor', 'chiller', 'generator']):
            if 'large' in description or 'industrial' in description:
                return 8000   # Large industrial equipment
            else:
                return 3000   # Standard equipment
        
        # Tanks and vessels
        elif any(indicator in description for indicator in ['tank', 'vessel', 'container']):
            if 'cryogenic' in description or 'large' in description:
                return 15000  # Large tanks
            else:
                return 5000   # Standard tanks
        
        # Motors and pumps
        elif any(indicator in description for indicator in ['motor', 'pump', 'fan', 'blower']):
            if 'large' in description or any(hp in description for hp in ['100 hp', '200 hp', '500 hp']):
                return 2000   # Large motors
            else:
                return 500    # Standard motors
        
        # Electronics and controllers
        elif any(indicator in description for indicator in ['controller', 'drive', 'vfd', 'panel', 'transformer']):
            if 'large' in description or 'industrial' in description:
                return 500    # Large electronics
            else:
                return 100    # Standard electronics
        
        # Sensors and small parts
        elif any(indicator in description for indicator in ['sensor', 'transmitter', 'gauge', 'valve']):
            return 50  # Small parts
        
        # Battery packs
        elif 'battery' in description or 'pack' in description:
            if 'large' in description or 'industrial' in description:
                return 1000   # Large battery packs
            else:
                return 200    # Standard battery packs
        
        # Default fallback
        else:
            return 1000  # Medium weight assumption
