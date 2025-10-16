"""
Disposition Scorer Module
Implements the D=(0.5×V)-(0.3×S)-(0.2×O) scoring algorithm
"""

import logging
from typing import Tuple, Dict

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DispositionScorer:
    """Calculates disposition scores using the weighted algorithm"""
    
    def __init__(self):
        """Initialize DispositionScorer with scoring weights"""
        
        # Scoring weights as per specification
        self.weights = {
            'value': 0.5,      # 50% weight on Value
            'storage': 0.3,    # 30% penalty for Storage
            'obsolescence': 0.2  # 20% penalty for Obsolescence
        }
        
        # Disposition thresholds
        self.disposition_thresholds = {
            'resell': 0.4,     # D >= 0.4 → Resell
            'liquidate': 0.0   # 0 <= D < 0.4 → Liquidate
            # D < 0 → Scrap
        }
    
    def calculate_disposition_score(self, value_score: float, storage_score: float, obsolescence_score: float) -> Tuple[float, str, Dict]:
        """
        Calculate disposition score using the formula: D = (0.5×V) - (0.3×S) - (0.2×O)
        
        Args:
            value_score (float): Value score (0.1, 0.5, or 1.0)
            storage_score (float): Storage score (0.1, 0.5, or 1.0)
            obsolescence_score (float): Obsolescence score (0.0, 0.5, or 1.0)
            
        Returns:
            Tuple[float, str, Dict]: (disposition_score, disposition_category, calculation_details)
        """
        # Calculate the disposition score
        disposition_score = (
            self.weights['value'] * value_score -
            self.weights['storage'] * storage_score -
            self.weights['obsolescence'] * obsolescence_score
        )
        
        # Determine disposition category
        disposition_category = self._determine_disposition_category(disposition_score)
        
        # Create calculation details for transparency
        calculation_details = {
            'value_component': self.weights['value'] * value_score,
            'storage_penalty': self.weights['storage'] * storage_score,
            'obsolescence_penalty': self.weights['obsolescence'] * obsolescence_score,
            'raw_score': disposition_score,
            'disposition_category': disposition_category,
            'reasoning': self._generate_reasoning(value_score, storage_score, obsolescence_score, disposition_score)
        }
        
        logger.debug(f"Disposition calculated: {disposition_category} (D={disposition_score:.3f})")
        
        return disposition_score, disposition_category, calculation_details
    
    def _determine_disposition_category(self, score: float) -> str:
        """
        Determine disposition category based on score
        
        Args:
            score (float): Disposition score
            
        Returns:
            str: Disposition category
        """
        if score >= self.disposition_thresholds['resell']:
            return "Resell"
        elif score >= self.disposition_thresholds['liquidate']:
            return "Liquidate"
        else:
            return "Scrap"
    
    def _generate_reasoning(self, value_score: float, storage_score: float, obsolescence_score: float, disposition_score: float) -> str:
        """
        Generate human-readable reasoning for the disposition decision
        
        Args:
            value_score (float): Value score
            storage_score (float): Storage score
            obsolescence_score (float): Obsolescence score
            disposition_score (float): Final disposition score
            
        Returns:
            str: Reasoning explanation
        """
        reasoning_parts = []
        
        # Value reasoning
        if value_score == 1.0:
            reasoning_parts.append("High value equipment")
        elif value_score == 0.5:
            reasoning_parts.append("Medium value equipment")
        else:
            reasoning_parts.append("Low value equipment")
        
        # Storage reasoning
        if storage_score == 1.0:
            reasoning_parts.append("very bulky storage requirements")
        elif storage_score == 0.5:
            reasoning_parts.append("moderate storage requirements")
        else:
            reasoning_parts.append("minimal storage requirements")
        
        # Obsolescence reasoning
        if obsolescence_score == 1.0:
            reasoning_parts.append("high obsolescence/condition issues")
        elif obsolescence_score == 0.5:
            reasoning_parts.append("moderate obsolescence/condition issues")
        else:
            reasoning_parts.append("low obsolescence/condition issues")
        
        # Final reasoning
        if disposition_score >= 0.4:
            reasoning_parts.append("→ Resell: High value justifies holding for marketplace")
        elif disposition_score >= 0.0:
            reasoning_parts.append("→ Liquidate: Moderate value but storage/condition concerns")
        else:
            reasoning_parts.append("→ Scrap: Low value + high storage/obsolescence costs")
        
        return " | ".join(reasoning_parts)
    
    def analyze_disposition_trends(self, results: list) -> Dict:
        """
        Analyze disposition trends across multiple products
        
        Args:
            results (list): List of disposition results
            
        Returns:
            Dict: Trend analysis
        """
        if not results:
            return {}
        
        # Count dispositions
        disposition_counts = {}
        total_value = 0
        total_storage = 0
        total_obsolescence = 0
        
        for result in results:
            category = result.get('disposition_category', 'Unknown')
            disposition_counts[category] = disposition_counts.get(category, 0) + 1
            
            total_value += result.get('value_score', 0)
            total_storage += result.get('storage_score', 0)
            total_obsolescence += result.get('obsolescence_score', 0)
        
        # Calculate averages
        num_products = len(results)
        avg_value = total_value / num_products
        avg_storage = total_storage / num_products
        avg_obsolescence = total_obsolescence / num_products
        
        return {
            'total_products': num_products,
            'disposition_breakdown': disposition_counts,
            'disposition_percentages': {k: (v/num_products)*100 for k, v in disposition_counts.items()},
            'average_scores': {
                'value': avg_value,
                'storage': avg_storage,
                'obsolescence': avg_obsolescence
            }
        }
