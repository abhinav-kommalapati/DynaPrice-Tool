"""
Data Loader Module
Handles reading Excel files with product descriptions in column headers
"""

import pandas as pd
import logging
from typing import List, Dict

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataLoader:
    """Handles loading Excel data with product descriptions in column headers"""
    
    def __init__(self, file_path: str):
        """
        Initialize DataLoader with file path
        
        Args:
            file_path (str): Path to the Excel file
        """
        self.file_path = file_path
        
    def load_excel(self) -> pd.DataFrame:
        """
        Load Excel file and extract product descriptions from column headers
        
        Returns:
            pd.DataFrame: DataFrame with extracted product descriptions
        """
        try:
            logger.info(f"Loading Excel file: {self.file_path}")
            
            # Read the Excel file
            df = pd.read_excel(self.file_path)
            
            logger.info(f"Loaded Excel with {len(df)} rows and {len(df.columns)} columns")
            
            # Extract product descriptions from column headers
            products = self._extract_products_from_headers(df)
            
            # Create new DataFrame with extracted products
            result_df = pd.DataFrame(products)
            
            logger.info(f"Extracted {len(result_df)} products from column headers")
            return result_df
            
        except Exception as e:
            logger.error(f"Error loading Excel file: {str(e)}")
            raise
    
    def _extract_products_from_headers(self, df: pd.DataFrame) -> List[Dict]:
        """
        Extract product descriptions from column headers
        
        Args:
            df (pd.DataFrame): Original DataFrame
            
        Returns:
            List[Dict]: List of product dictionaries
        """
        products = []
        
        for col_idx, col_name in enumerate(df.columns):
            # Skip the first column (usually metadata)
            if col_idx == 0:
                continue
                
            # Clean up the column name to extract product description
            description = str(col_name)
            
            # Remove common prefixes
            prefixes_to_remove = [
                '\nProduct Description:\n',
                'Product Description:\n',
                '\nEdit\nProduct Description:\n',
                'Edit\nProduct Description:\n'
            ]
            
            for prefix in prefixes_to_remove:
                if description.startswith(prefix):
                    description = description.replace(prefix, '').strip()
                    break
            
            # Skip if description is too short or looks like metadata
            if len(description) < 50 or description.startswith('http'):
                continue
            
            products.append({
                'Product_ID': f"PROD_{len(products) + 1:03d}",
                'Description': description,
                'Original_Column': col_idx
            })
        
        return products
