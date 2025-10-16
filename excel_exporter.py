"""
Excel Exporter Module
Exports enriched data with all calculated fields to Excel
"""

import pandas as pd
import logging
from typing import Dict, Any
from datetime import datetime

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ExcelExporter:
    """Handles exporting enriched data to Excel with all calculated fields"""
    
    def __init__(self, output_path: str):
        """
        Initialize ExcelExporter with output path
        
        Args:
            output_path (str): Path for the output Excel file
        """
        self.output_path = output_path
    
    def export_results(self, enriched_data: list, summary_stats: Dict = None) -> bool:
        """
        Export enriched data to Excel with all calculated fields
        
        Args:
            enriched_data (list): List of enriched product data
            summary_stats (Dict, optional): Summary statistics
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            logger.info(f"Exporting {len(enriched_data)} products to Excel: {self.output_path}")
            
            # Create DataFrame from enriched data
            df = pd.DataFrame(enriched_data)
            
            # Reorder columns for better presentation
            column_order = [
                'Product_ID',
                'Description',
                'Equipment_Type',
                'Estimated_Price',
                'Value_Category',
                'Value_Score',
                'Weight_Lbs',
                'Storage_Category',
                'Storage_Score',
                'Condition',
                'Year',
                'Obsolescence_Category',
                'Obsolescence_Score',
                'Disposition_Score',
                'Disposition_Category',
                'Reasoning',
                'Original_Column'
            ]
            
            # Only include columns that exist
            existing_columns = [col for col in column_order if col in df.columns]
            other_columns = [col for col in df.columns if col not in existing_columns]
            
            df = df[existing_columns + other_columns]
            
            # Export to Excel with formatting
            with pd.ExcelWriter(self.output_path, engine='openpyxl') as writer:
                # Main results sheet
                df.to_excel(writer, sheet_name='Disposition_Analysis', index=False)
                
                # Format the main sheet
                worksheet = writer.sheets['Disposition_Analysis']
                self._format_worksheet(worksheet)
                
                # Add summary sheet if provided
                if summary_stats:
                    self._add_summary_sheet(writer, summary_stats, enriched_data)
            
            logger.info(f"Successfully exported to: {self.output_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error exporting to Excel: {str(e)}")
            return False
    
    def _format_worksheet(self, worksheet):
        """Format the main worksheet for better readability"""
        
        # Auto-adjust column widths
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            
            # Set column width with reasonable limits
            adjusted_width = min(max(max_length + 2, 10), 60)
            worksheet.column_dimensions[column_letter].width = adjusted_width
        
        # Format specific columns
        for cell in worksheet[1]:  # Header row
            cell.font = cell.font.copy(bold=True)
        
        # Format numeric columns
        for col_idx, col_name in enumerate(worksheet[1], 1):
            if col_name.value in ['Estimated_Price', 'Weight_Lbs', 'Disposition_Score']:
                column_letter = worksheet.cell(row=1, column=col_idx).column_letter
                
                # Format as numbers with appropriate decimal places
                for row in range(2, worksheet.max_row + 1):
                    cell = worksheet[f"{column_letter}{row}"]
                    if cell.value is not None:
                        if col_name.value == 'Estimated_Price':
                            cell.number_format = '$#,##0'
                        elif col_name.value == 'Weight_Lbs':
                            cell.number_format = '#,##0'
                        elif col_name.value == 'Disposition_Score':
                            cell.number_format = '0.000'
    
    def _add_summary_sheet(self, writer, summary_stats: Dict, enriched_data: list):
        """Add a summary statistics sheet"""
        
        summary_data = []
        
        # Overall statistics
        summary_data.append(["DISPOSITION ANALYSIS SUMMARY", ""])
        summary_data.append(["Generated on", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
        summary_data.append(["", ""])
        
        # Disposition breakdown
        if 'disposition_breakdown' in summary_stats:
            summary_data.append(["DISPOSITION BREAKDOWN", ""])
            for category, count in summary_stats['disposition_breakdown'].items():
                percentage = summary_stats.get('disposition_percentages', {}).get(category, 0)
                summary_data.append([f"{category}", f"{count} products ({percentage:.1f}%)"])
            summary_data.append(["", ""])
        
        # Average scores
        if 'average_scores' in summary_stats:
            summary_data.append(["AVERAGE SCORES", ""])
            avg_scores = summary_stats['average_scores']
            summary_data.append(["Average Value Score", f"{avg_scores.get('value', 0):.3f}"])
            summary_data.append(["Average Storage Score", f"{avg_scores.get('storage', 0):.3f}"])
            summary_data.append(["Average Obsolescence Score", f"{avg_scores.get('obsolescence', 0):.3f}"])
            summary_data.append(["", ""])
        
        # Equipment type breakdown
        equipment_types = {}
        for item in enriched_data:
            eq_type = item.get('Equipment_Type', 'Unknown')
            equipment_types[eq_type] = equipment_types.get(eq_type, 0) + 1
        
        if equipment_types:
            summary_data.append(["EQUIPMENT TYPE BREAKDOWN", ""])
            for eq_type, count in sorted(equipment_types.items(), key=lambda x: x[1], reverse=True):
                percentage = (count / len(enriched_data)) * 100
                summary_data.append([f"{eq_type.replace('_', ' ').title()}", f"{count} products ({percentage:.1f}%)"])
            summary_data.append(["", ""])
        
        # Value category breakdown
        value_categories = {}
        for item in enriched_data:
            value_cat = item.get('Value_Category', 'Unknown')
            value_categories[value_cat] = value_categories.get(value_cat, 0) + 1
        
        if value_categories:
            summary_data.append(["VALUE CATEGORY BREAKDOWN", ""])
            for value_cat, count in sorted(value_categories.items(), key=lambda x: x[1], reverse=True):
                percentage = (count / len(enriched_data)) * 100
                summary_data.append([f"{value_cat}", f"{count} products ({percentage:.1f}%)"])
        
        # Create summary DataFrame and write to Excel
        summary_df = pd.DataFrame(summary_data, columns=["Metric", "Value"])
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # Format summary sheet
        summary_worksheet = writer.sheets['Summary']
        for column in summary_worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            
            adjusted_width = min(max(max_length + 2, 15), 50)
            summary_worksheet.column_dimensions[column_letter].width = adjusted_width
        
        # Make headers bold
        for cell in summary_worksheet[1]:
            cell.font = cell.font.copy(bold=True)
