"""
Main Pipeline for Advanced Equipment Disposition Analysis
Implements the D=(0.5×V)-(0.3×S)-(0.2×O) scoring algorithm
"""

import logging
import sys
import os
from datetime import datetime
from typing import List, Dict

# Import our custom modules
from data_loader import DataLoader
from price_categorizer import PriceCategorizer
from storage_calculator import StorageCalculator
from condition_analyzer import ConditionAnalyzer
from disposition_scorer import DispositionScorer
from excel_exporter import ExcelExporter
from excel_updater import ExcelUpdater

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('equipment_disposition.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class EquipmentDispositionPipeline:
    """Main pipeline for advanced equipment disposition analysis"""
    
    def __init__(self, input_file: str, output_file: str = "disposition_analysis.xlsx"):
        """
        Initialize the pipeline
        
        Args:
            input_file (str): Path to input Excel file
            output_file (str): Path to output Excel file
        """
        self.input_file = input_file
        self.output_file = output_file
        self.start_time = None
        self.end_time = None
        
        # Initialize components
        self.data_loader = None
        self.price_categorizer = None
        self.storage_calculator = None
        self.condition_analyzer = None
        self.disposition_scorer = None
        self.excel_exporter = None
        
        # Results storage
        self.enriched_data = []
    
    def _validate_inputs(self) -> bool:
        """
        Validate input parameters
        
        Returns:
            bool: True if valid, False otherwise
        """
        logger.info("Validating inputs...")
        
        # Check if input file exists
        if not os.path.exists(self.input_file):
            logger.error(f"Input file not found: {self.input_file}")
            return False
        
        logger.info("Input validation passed")
        return True
    
    def _initialize_components(self) -> bool:
        """
        Initialize all pipeline components
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            logger.info("Initializing pipeline components...")
            
            self.data_loader = DataLoader(self.input_file)
            self.price_categorizer = PriceCategorizer()
            self.storage_calculator = StorageCalculator()
            self.condition_analyzer = ConditionAnalyzer()
            self.disposition_scorer = DispositionScorer()
            self.excel_exporter = ExcelExporter(self.output_file)
            
            logger.info("All components initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error initializing components: {str(e)}")
            return False
    
    def _process_single_product(self, product_data: Dict) -> Dict:
        """
        Process a single product through the complete pipeline
        
        Args:
            product_data (Dict): Product data dictionary
            
        Returns:
            Dict: Enriched product data with all calculations
        """
        description = product_data['Description']
        product_id = product_data['Product_ID']
        
        logger.info(f"Processing {product_id}: {description[:50]}...")
        
        try:
            # Step 1: Price categorization
            equipment_type, value_category, value_score, estimated_price = self.price_categorizer.categorize_product(description)
            
            # Step 2: Storage cost calculation
            storage_category, weight_lbs, storage_score = self.storage_calculator.calculate_storage_cost(description)
            
            # Step 3: Condition analysis
            condition, year, obsolescence_category, obsolescence_score = self.condition_analyzer.analyze_condition(description)
            
            # Step 4: Disposition scoring
            disposition_score, disposition_category, calculation_details = self.disposition_scorer.calculate_disposition_score(
                value_score, storage_score, obsolescence_score
            )
            
            # Compile enriched data
            enriched_product = {
                **product_data,  # Include original data
                'Equipment_Type': equipment_type,
                'Estimated_Price': estimated_price,
                'Value_Category': value_category,
                'Value_Score': value_score,
                'Weight_Lbs': weight_lbs,
                'Storage_Category': storage_category,
                'Storage_Score': storage_score,
                'Condition': condition,
                'Year': year,
                'Obsolescence_Category': obsolescence_category,
                'Obsolescence_Score': obsolescence_score,
                'Disposition_Score': disposition_score,
                'Disposition_Category': disposition_category,
                'Reasoning': calculation_details['reasoning']
            }
            
            logger.info(f"  → {disposition_category} (Score: {disposition_score:.3f})")
            
            return enriched_product
            
        except Exception as e:
            logger.error(f"Error processing {product_id}: {str(e)}")
            # Return minimal data for failed products
            return {
                **product_data,
                'Equipment_Type': 'Unknown',
                'Estimated_Price': 0,
                'Value_Category': 'Unknown',
                'Value_Score': 0.1,
                'Weight_Lbs': 1000,
                'Storage_Category': 'Unknown',
                'Storage_Score': 0.5,
                'Condition': 'Unknown',
                'Year': 2010,
                'Obsolescence_Category': 'Unknown',
                'Obsolescence_Score': 0.5,
                'Disposition_Score': -0.2,
                'Disposition_Category': 'Scrap',
                'Reasoning': f'Processing error: {str(e)}'
            }
    
    def run_pipeline(self) -> bool:
        """
        Run the complete disposition analysis pipeline
        
        Returns:
            bool: True if successful, False otherwise
        """
        self.start_time = datetime.now()
        logger.info("=" * 70)
        logger.info("EQUIPMENT DISPOSITION ANALYSIS PIPELINE")
        logger.info("=" * 70)
        logger.info(f"Started at: {self.start_time}")
        logger.info(f"Input file: {self.input_file}")
        logger.info(f"Output file: {self.output_file}")
        
        try:
            # Step 1: Validate inputs
            if not self._validate_inputs():
                return False
            
            # Step 2: Initialize components
            if not self._initialize_components():
                return False
            
            # Step 3: Load data
            logger.info("=" * 50)
            logger.info("STEP 1: LOADING DATA")
            logger.info("=" * 50)
            
            df = self.data_loader.load_excel()
            logger.info(f"Loaded {len(df)} products for analysis")
            
            # Step 4: Process each product
            logger.info("=" * 50)
            logger.info("STEP 2: PROCESSING PRODUCTS")
            logger.info("=" * 50)
            
            self.enriched_data = []
            for idx, row in df.iterrows():
                product_data = row.to_dict()
                enriched_product = self._process_single_product(product_data)
                self.enriched_data.append(enriched_product)
            
            # Step 5: Generate summary statistics
            logger.info("=" * 50)
            logger.info("STEP 3: GENERATING SUMMARY")
            logger.info("=" * 50)
            
            summary_stats = self.disposition_scorer.analyze_disposition_trends(self.enriched_data)
            
            # Log summary
            logger.info("DISPOSITION SUMMARY:")
            for category, count in summary_stats['disposition_breakdown'].items():
                percentage = summary_stats['disposition_percentages'][category]
                logger.info(f"  {category}: {count} products ({percentage:.1f}%)")
            
            # Step 6: Export results
            logger.info("=" * 50)
            logger.info("STEP 4: EXPORTING RESULTS")
            logger.info("=" * 50)
            
            # Export to separate analysis file
            if self.excel_exporter.export_results(self.enriched_data, summary_stats):
                logger.info(f"Detailed analysis exported to: {self.output_file}")
            else:
                logger.error("Export failed")
                return False
            
            # Also update the original Excel file
            logger.info("=" * 50)
            logger.info("STEP 5: UPDATING ORIGINAL EXCEL")
            logger.info("=" * 50)
            
            excel_updater = ExcelUpdater(self.input_file)
            if excel_updater.update_with_results(self.enriched_data):
                logger.info(f"Original file updated: {self.input_file}")
            else:
                logger.warning("Failed to update original file (detailed results still available)")
            
            # Pipeline completed successfully
            self.end_time = datetime.now()
            duration = self.end_time - self.start_time
            
            logger.info("=" * 70)
            logger.info("PIPELINE COMPLETED SUCCESSFULLY")
            logger.info("=" * 70)
            logger.info(f"Total processing time: {duration}")
            logger.info(f"Products processed: {len(self.enriched_data)}")
            logger.info(f"Output file: {self.output_file}")
            logger.info("=" * 70)
            
            return True
            
        except Exception as e:
            logger.error(f"Pipeline failed with error: {str(e)}")
            self.end_time = datetime.now()
            if self.start_time:
                duration = self.end_time - self.start_time
                logger.error(f"Pipeline failed after: {duration}")
            return False

def main():
    """Main function to run the disposition analysis pipeline"""
    
    # Default file paths
    input_file = "xcelTest.xlsx"
    output_file = "disposition_analysis.xlsx"
    
    # Check command line arguments
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    
    logger.info("Advanced Equipment Disposition Analysis Tool")
    logger.info("Implementing D=(0.5×V)-(0.3×S)-(0.2×O) scoring algorithm")
    
    # Create and run pipeline
    pipeline = EquipmentDispositionPipeline(input_file, output_file)
    
    success = pipeline.run_pipeline()
    
    if success:
        logger.info("Analysis completed successfully!")
        sys.exit(0)
    else:
        logger.error("Analysis failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
