"""
Excel Updater Module
Updates the original Excel file with disposition analysis results
"""

import pandas as pd
import logging
from typing import Dict, List
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ExcelUpdater:
    """Updates the original Excel file with disposition analysis in-place"""
    
    def __init__(self, input_file: str):
        """
        Initialize ExcelUpdater
        
        Args:
            input_file (str): Path to the Excel file to update
        """
        self.input_file = input_file
    
    def update_with_results(self, enriched_data: List[Dict]) -> bool:
        """
        Update the original Excel file with disposition results
        
        Args:
            enriched_data (List[Dict]): List of enriched product data
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            logger.info(f"Updating original Excel file: {self.input_file}")
            
            # Read original Excel
            original_df = pd.read_excel(self.input_file)
            
            # Create rows for each disposition field
            disposition_rows = self._create_disposition_rows(enriched_data, original_df.columns)
            
            # Append rows to original DataFrame
            for row_data in disposition_rows:
                original_df = pd.concat([original_df, pd.DataFrame([row_data])], ignore_index=True)
            
            # Save back to the same file
            with pd.ExcelWriter(self.input_file, engine='openpyxl', mode='w') as writer:
                original_df.to_excel(writer, sheet_name='Sheet1', index=False)
                
                # Format the worksheet
                self._format_disposition_section(writer.sheets['Sheet1'], len(original_df) - len(disposition_rows))
            
            logger.info(f"Successfully updated: {self.input_file}")
            logger.info(f"Added {len(disposition_rows)} disposition analysis rows")
            
            return True
            
        except Exception as e:
            logger.error(f"Error updating Excel file: {str(e)}")
            return False
    
    def _create_disposition_rows(self, enriched_data: List[Dict], original_columns) -> List[Dict]:
        """
        Create disposition rows that match the original Excel structure
        
        Args:
            enriched_data (List[Dict]): Enriched product data
            original_columns: Original Excel columns
            
        Returns:
            List[Dict]: List of rows to add
        """
        # Create rows for different disposition fields
        rows = []
        
        # Row 1: Disposition Category
        row_disposition = {original_columns[0]: 'DISPOSITION CATEGORY'}
        for product in enriched_data:
            col_idx = product['Original_Column']
            if col_idx < len(original_columns):
                row_disposition[original_columns[col_idx]] = product['Disposition_Category']
        rows.append(row_disposition)
        
        # Row 2: Disposition Score
        row_score = {original_columns[0]: 'DISPOSITION SCORE'}
        for product in enriched_data:
            col_idx = product['Original_Column']
            if col_idx < len(original_columns):
                row_score[original_columns[col_idx]] = f"{product['Disposition_Score']:.3f}"
        rows.append(row_score)
        
        # Row 3: Estimated Price
        row_price = {original_columns[0]: 'ESTIMATED PRICE'}
        for product in enriched_data:
            col_idx = product['Original_Column']
            if col_idx < len(original_columns):
                row_price[original_columns[col_idx]] = f"${product['Estimated_Price']:,.0f}"
        rows.append(row_price)
        
        # Row 4: Equipment Type
        row_equipment = {original_columns[0]: 'EQUIPMENT TYPE'}
        for product in enriched_data:
            col_idx = product['Original_Column']
            if col_idx < len(original_columns):
                eq_type = product['Equipment_Type'].replace('_', ' ').title()
                row_equipment[original_columns[col_idx]] = eq_type
        rows.append(row_equipment)
        
        # Row 5: Storage Category
        row_storage = {original_columns[0]: 'STORAGE CATEGORY'}
        for product in enriched_data:
            col_idx = product['Original_Column']
            if col_idx < len(original_columns):
                row_storage[original_columns[col_idx]] = f"{product['Storage_Category']} ({product['Weight_Lbs']:,.0f} lbs)"
        rows.append(row_storage)
        
        # Row 6: Condition
        row_condition = {original_columns[0]: 'CONDITION'}
        for product in enriched_data:
            col_idx = product['Original_Column']
            if col_idx < len(original_columns):
                row_condition[original_columns[col_idx]] = f"{product['Condition']} (Year: {product['Year']})"
        rows.append(row_condition)
        
        # Row 7: Reasoning
        row_reasoning = {original_columns[0]: 'REASONING'}
        for product in enriched_data:
            col_idx = product['Original_Column']
            if col_idx < len(original_columns):
                row_reasoning[original_columns[col_idx]] = product['Reasoning']
        rows.append(row_reasoning)
        
        return rows
    
    def _format_disposition_section(self, worksheet, start_row: int):
        """
        Format the disposition analysis section
        
        Args:
            worksheet: openpyxl worksheet
            start_row (int): Starting row of disposition section
        """
        # Define colors for different dispositions
        disposition_colors = {
            'Resell': 'C6EFCE',      # Light green
            'Liquidate': 'FFEB9C',   # Light yellow
            'Scrap': 'FFC7CE'        # Light red
        }
        
        # Format header cells (first column)
        for row in range(start_row + 2, start_row + 9):
            cell = worksheet.cell(row=row, column=1)
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')
            cell.alignment = Alignment(horizontal='left', vertical='center')
        
        # Format disposition cells with colors
        disposition_row = start_row + 2
        for col in range(2, worksheet.max_column + 1):
            cell = worksheet.cell(row=disposition_row, column=col)
            if cell.value:
                disposition = str(cell.value)
                if disposition in disposition_colors:
                    cell.fill = PatternFill(start_color=disposition_colors[disposition], 
                                          end_color=disposition_colors[disposition], 
                                          fill_type='solid')
                cell.font = Font(bold=True)
                cell.alignment = Alignment(horizontal='center', vertical='center')
