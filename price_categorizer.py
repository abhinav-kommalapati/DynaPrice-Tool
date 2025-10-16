"""
Price Categorization Module
Implements the price categorization logic based on equipment type
"""

import re
import logging
from typing import Dict, Tuple

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PriceCategorizer:
    """Categorizes products by price range based on equipment type"""
    
    def __init__(self):
        """Initialize PriceCategorizer with price categories"""
        
        # Price categories by equipment type
        self.price_categories = {
            'heavy_equipment': {
                'low': 15000,
                'high': 50000,
                'keywords': ['excavator', 'loader', 'bulldozer', 'crane', 'truck', 'tractor', 'forklift', 'chiller', 'tank']
            },
            'industrial_electronics': {
                'low': 2000,
                'high': 8000,
                'keywords': ['controller', 'drive', 'vfd', 'inverter', 'relay', 'contactor', 'panel', 'transformer']
            },
            'batteries_energy': {
                'low': 5000,
                'high': 20000,
                'keywords': ['battery', 'pack', 'energy', 'power', 'ups', 'generator']
            },
            'sensors_parts': {
                'low': 500,
                'high': 2000,
                'keywords': ['sensor', 'transmitter', 'gauge', 'valve', 'motor', 'pump', 'compressor', 'proximitor']
            }
        }
        
        # Default category for unknown equipment
        self.default_category = 'sensors_parts'
        
    def categorize_product(self, description: str, estimated_price: float = None) -> Tuple[str, str, float, float]:
        """
        Categorize a product by price range
        
        Args:
            description (str): Product description
            estimated_price (float, optional): Estimated price if available
            
        Returns:
            Tuple[str, str, float, float]: (equipment_type, value_category, value_score, estimated_price)
        """
        # Determine equipment type
        equipment_type = self._identify_equipment_type(description)
        
        # Get price category for this equipment type
        category_info = self.price_categories.get(equipment_type, self.price_categories[self.default_category])
        
        # If no estimated price provided, estimate based on description
        if estimated_price is None:
            estimated_price = self._estimate_price_from_description(description, equipment_type)
        
        # Determine value category and score
        if estimated_price < category_info['low']:
            value_category = "Low Value"
            value_score = 0.1  # Low value score
        elif estimated_price <= category_info['high']:
            value_category = "Medium Value"
            value_score = 0.5  # Medium value score
        else:
            value_category = "High Value"
            value_score = 1.0  # High value score
        
        logger.debug(f"Product categorized: {equipment_type}, {value_category} (${estimated_price:,.0f})")
        
        return equipment_type, value_category, value_score, estimated_price
    
    def _identify_equipment_type(self, description: str) -> str:
        """
        Identify equipment type from description
        
        Args:
            description (str): Product description
            
        Returns:
            str: Equipment type category
        """
        description_lower = description.lower()
        
        # Check each category for keywords
        for category, info in self.price_categories.items():
            for keyword in info['keywords']:
                if keyword in description_lower:
                    return category
        
        # Default to sensors_parts if no match
        return self.default_category
    
    def _estimate_price_from_description(self, description: str, equipment_type: str) -> float:
        """
        Estimate price from description using heuristics
        
        Args:
            description (str): Product description
            equipment_type (str): Equipment type category
            
        Returns:
            float: Estimated price
        """
        description_lower = description.lower()
        
        # Extract numerical values that might indicate price
        price_indicators = re.findall(r'\$?(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)\s*(?:k|thousand|million)?', description_lower)
        
        if price_indicators:
            # Use the largest number found as price indicator
            max_price = max([float(p.replace(',', '')) for p in price_indicators])
            
            # If it's a large number, assume it's in thousands
            if max_price > 1000:
                return max_price
            else:
                return max_price * 1000  # Convert to full price
        
        # Fallback: estimate based on equipment type and size indicators
        category_info = self.price_categories[equipment_type]
        
        # Look for size/weight indicators that suggest higher value
        if any(indicator in description_lower for indicator in ['large', 'heavy', 'industrial', 'commercial', 'high capacity']):
            return category_info['high'] * 1.2  # Above high threshold
        elif any(indicator in description_lower for indicator in ['portable', 'small', 'compact']):
            return category_info['low'] * 0.8   # Below low threshold
        else:
            return (category_info['low'] + category_info['high']) / 2  # Mid-range estimate
