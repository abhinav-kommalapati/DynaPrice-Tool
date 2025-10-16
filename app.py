"""
Streamlit Web Interface for Equipment Disposition Analysis Tool
Provides a user-friendly interface for uploading Excel files and downloading disposition results
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import tempfile
import os
import logging
from datetime import datetime
from main import EquipmentDispositionPipeline

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Equipment Disposition Analysis",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
    <style>
    /* Import professional font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global styles */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }
    
    /* Main container - clean enterprise look */
    .main {
        background-color: #f8f9fa;
    }
    
    .block-container {
        background: white;
        padding: 2.5rem !important;
        max-width: 1400px;
    }
    
    /* Main header - bold and professional */
    .main-header {
        font-size: 2rem;
        font-weight: 700;
        color: #1a202c;
        text-align: left;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
        border-bottom: 3px solid #2563eb;
        padding-bottom: 0.75rem;
        display: inline-block;
    }
    
    /* Sub header */
    .sub-header {
        font-size: 0.95rem;
        font-weight: 400;
        color: #64748b;
        text-align: left;
        margin-bottom: 2.5rem;
        margin-top: 0.5rem;
    }
    
    /* Metric cards - clean enterprise style */
    [data-testid="metric-container"] {
        background: white;
        border: 1px solid #e2e8f0;
        border-left: 4px solid #2563eb;
        border-radius: 8px;
        padding: 1.25rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
        transition: box-shadow 0.2s ease;
    }
    
    [data-testid="metric-container"]:hover {
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
    }
    
    /* Download button - corporate blue */
    .stDownloadButton button {
        background-color: #2563eb;
        color: white;
        font-size: 0.95rem;
        font-weight: 600;
        padding: 0.75rem 1.5rem;
        border-radius: 6px;
        border: none;
        width: 100%;
        transition: all 0.2s ease;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    }
    
    .stDownloadButton button:hover {
        background-color: #1d4ed8;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
    }
    
    /* Primary button - solid professional */
    .stButton button[kind="primary"] {
        background-color: #2563eb;
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 6px;
        padding: 0.75rem 1.5rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
        transition: all 0.2s ease;
    }
    
    .stButton button[kind="primary"]:hover {
        background-color: #1d4ed8;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
    }
    
    /* Upload section - professional */
    [data-testid="stFileUploader"] {
        border: 2px dashed #cbd5e1;
        border-radius: 8px;
        padding: 2.5rem 2rem;
        background-color: #f8fafc;
        transition: all 0.2s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #2563eb;
        background-color: #f1f5f9;
    }
    
    /* Sidebar - enterprise gray */
    [data-testid="stSidebar"] {
        background-color: #f8f9fa;
        border-right: 1px solid #dee2e6;
    }
    
    [data-testid="stSidebar"] h1 {
        font-size: 1.25rem;
        font-weight: 700;
        color: #1a202c;
        margin-bottom: 1rem;
        padding-bottom: 0.75rem;
        border-bottom: 2px solid #2563eb;
    }
    
    /* Info box - clean and professional */
    .stAlert {
        border-radius: 6px;
        border-left: 4px solid #2563eb;
        background-color: #eff6ff;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
    }
    
    /* Metrics styling - bold numbers */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #1a202c;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 0.75rem;
        font-weight: 600;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    [data-testid="stMetricDelta"] {
        font-size: 0.85rem;
        font-weight: 500;
    }
    
    /* Data table - clean corporate style */
    .dataframe {
        font-size: 0.875rem;
        border: 1px solid #e2e8f0 !important;
        border-radius: 6px;
        overflow: hidden;
    }
    
    .dataframe thead tr th {
        background-color: #f1f5f9 !important;
        color: #1e293b !important;
        font-weight: 600 !important;
        padding: 0.875rem !important;
        border-bottom: 2px solid #cbd5e1 !important;
        text-align: left !important;
    }
    
    .dataframe tbody tr {
        border-bottom: 1px solid #f1f5f9 !important;
    }
    
    .dataframe tbody tr:hover {
        background-color: #f8fafc !important;
    }
    
    /* Success/warning/error boxes - solid colors */
    .stSuccess {
        background-color: #ecfdf5;
        border-left: 4px solid #10b981;
        border-radius: 6px;
        color: #065f46;
    }
    
    .stWarning {
        background-color: #fffbeb;
        border-left: 4px solid #f59e0b;
        border-radius: 6px;
        color: #92400e;
    }
    
    .stError {
        background-color: #fef2f2;
        border-left: 4px solid #ef4444;
        border-radius: 6px;
        color: #991b1b;
    }
    
    /* Chart containers - enterprise style */
    .js-plotly-plot {
        border-radius: 8px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
        padding: 1rem;
        background: white;
    }
    
    /* Section headers - professional */
    h2 {
        font-weight: 700;
        font-size: 1.5rem;
        color: #1a202c;
        letter-spacing: -0.01em;
        margin-top: 2.5rem;
        margin-bottom: 1.25rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e2e8f0;
    }
    
    h3 {
        font-weight: 600;
        font-size: 1.125rem;
        color: #334155;
        letter-spacing: -0.01em;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    
    /* Clean dividers */
    hr {
        border: none;
        height: 1px;
        background-color: #e2e8f0;
        margin: 2.5rem 0;
    }
    
    /* Progress bar - solid blue */
    .stProgress > div > div {
        background-color: #2563eb;
        border-radius: 4px;
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #2563eb !important;
    }
    </style>
""", unsafe_allow_html=True)

def create_disposition_pie_chart(enriched_data):
    """Create a pie chart showing disposition distribution"""
    disposition_counts = {}
    for product in enriched_data:
        category = product.get('Disposition_Category', 'Unknown')
        disposition_counts[category] = disposition_counts.get(category, 0) + 1
    
    colors = {
        'Resell': '#10b981',      # Professional green
        'Liquidate': '#f59e0b',   # Professional amber
        'Scrap': '#ef4444'        # Professional red
    }
    
    fig = go.Figure(data=[go.Pie(
        labels=list(disposition_counts.keys()),
        values=list(disposition_counts.values()),
        marker=dict(colors=[colors.get(k, '#95a5a6') for k in disposition_counts.keys()]),
        textinfo='label+percent',
        textfont_size=14,
        hole=0.3
    )])
    
    fig.update_layout(
        title={
            'text': "Disposition Distribution",
            'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Inter'},
            'x': 0.5,
            'xanchor': 'center'
        },
        height=400,
        showlegend=True,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'family': 'Inter'},
        margin=dict(t=80, b=40, l=40, r=40)
    )
    
    return fig

def create_value_distribution_chart(enriched_data):
    """Create a bar chart showing value distribution"""
    value_categories = {}
    for product in enriched_data:
        value_cat = product.get('Value_Category', 'Unknown')
        value_categories[value_cat] = value_categories.get(value_cat, 0) + 1
    
    fig = go.Figure(data=[go.Bar(
        x=list(value_categories.keys()),
        y=list(value_categories.values()),
        marker_color=['#ef4444', '#f59e0b', '#10b981'],
        text=list(value_categories.values()),
        textposition='auto',
    )])
    
    fig.update_layout(
        title={
            'text': "Value Category Distribution",
            'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Inter'},
            'x': 0.5,
            'xanchor': 'center'
        },
        xaxis_title="Value Category",
        yaxis_title="Number of Products",
        height=400,
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'family': 'Inter'},
        xaxis={'gridcolor': '#f0f0f0'},
        yaxis={'gridcolor': '#f0f0f0'},
        margin=dict(t=80, b=60, l=60, r=40)
    )
    
    return fig

def create_score_distribution_chart(enriched_data):
    """Create a histogram of disposition scores"""
    scores = [product.get('Disposition_Score', 0) for product in enriched_data]
    
    fig = go.Figure(data=[go.Histogram(
        x=scores,
        nbinsx=20,
        marker_color='#2563eb',
        opacity=0.75
    )])
    
    fig.add_vline(x=0.4, line_dash="dash", line_color="green", annotation_text="Resell Threshold")
    fig.add_vline(x=0, line_dash="dash", line_color="red", annotation_text="Scrap Threshold")
    
    fig.update_layout(
        title={
            'text': "Disposition Score Distribution",
            'font': {'size': 20, 'color': '#1a1a1a', 'family': 'Inter'},
            'x': 0.5,
            'xanchor': 'center'
        },
        xaxis_title="Disposition Score",
        yaxis_title="Number of Products",
        height=400,
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'family': 'Inter'},
        xaxis={'gridcolor': '#f0f0f0'},
        yaxis={'gridcolor': '#f0f0f0'},
        margin=dict(t=80, b=60, l=60, r=40)
    )
    
    return fig

def display_summary_statistics(enriched_data):
    """Display summary statistics in columns"""
    col1, col2, col3, col4 = st.columns(4)
    
    # Calculate statistics
    total_products = len(enriched_data)
    resell_count = sum(1 for p in enriched_data if p.get('Disposition_Category') == 'Resell')
    liquidate_count = sum(1 for p in enriched_data if p.get('Disposition_Category') == 'Liquidate')
    scrap_count = sum(1 for p in enriched_data if p.get('Disposition_Category') == 'Scrap')
    
    # Calculate total estimated value
    total_value = sum(p.get('Estimated_Price', 0) for p in enriched_data)
    
    with col1:
        st.metric(
            label="Total Products",
            value=total_products,
            help="Total number of products analyzed"
        )
    
    with col2:
        st.metric(
            label="Resell",
            value=resell_count,
            delta=f"{(resell_count/total_products*100):.1f}%" if total_products > 0 else "0%",
            help="High-value products recommended for resale"
        )
    
    with col3:
        st.metric(
            label="Liquidate",
            value=liquidate_count,
            delta=f"{(liquidate_count/total_products*100):.1f}%" if total_products > 0 else "0%",
            help="Medium-value products for quick liquidation"
        )
    
    with col4:
        st.metric(
            label="Scrap",
            value=scrap_count,
            delta=f"{(scrap_count/total_products*100):.1f}%" if total_products > 0 else "0%",
            help="Low-value or obsolete products for scrapping"
        )
    
    st.divider()
    
    col5, col6, col7 = st.columns(3)
    
    with col5:
        avg_score = sum(p.get('Disposition_Score', 0) for p in enriched_data) / total_products if total_products > 0 else 0
        st.metric(
            label="Avg. Score",
            value=f"{avg_score:.3f}",
            help="Average disposition score across all products"
        )
    
    with col6:
        st.metric(
            label="Total Value",
            value=f"${total_value:,.0f}",
            help="Sum of all estimated product prices"
        )
    
    with col7:
        avg_value = total_value / total_products if total_products > 0 else 0
        st.metric(
            label="Avg. Value",
            value=f"${avg_value:,.0f}",
            help="Average estimated price per product"
        )

def display_detailed_results(enriched_data):
    """Display detailed results in a table"""
    st.subheader("Detailed Analysis Results")
    
    # Prepare data for display
    display_data = []
    for idx, product in enumerate(enriched_data, 1):
        display_data.append({
            "ID": idx,
            "Product Type": product.get('Equipment_Type', 'N/A'),
            "Disposition": product.get('Disposition_Category', 'N/A'),
            "Score": f"{product.get('Disposition_Score', 0):.3f}",
            "Est. Price": f"${product.get('Estimated_Price', 0):,.0f}",
            "Value": product.get('Value_Category', 'N/A'),
            "Storage": product.get('Storage_Category', 'N/A'),
            "Condition": product.get('Condition', 'N/A'),
        })
    
    df = pd.DataFrame(display_data)
    
    # Add color coding
    def color_disposition(val):
        color_map = {
            'Resell': 'background-color: #ecfdf5; color: #065f46; font-weight: 500',
            'Liquidate': 'background-color: #fffbeb; color: #92400e; font-weight: 500',
            'Scrap': 'background-color: #fef2f2; color: #991b1b; font-weight: 500'
        }
        return color_map.get(val, '')
    
    styled_df = df.style.map(color_disposition, subset=['Disposition'])
    st.dataframe(styled_df, use_container_width=True, height=400)

def main():
    """Main Streamlit application"""
    
    # Header
    st.markdown('<div class="main-header">Equipment Disposition Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Intelligent Equipment Valuation & Disposition Recommendations</div>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.title("About")
        st.info("""
        **Workflow:**
        
        1. Upload your Excel file with equipment data
        2. System analyzes value, storage costs, and condition
        3. Review disposition recommendations
        4. Download comprehensive analysis report
        """)
        
        st.divider()
        st.caption("DynaPrice Analytics Platform | v1.0")
    
    # Main content area
    st.markdown("---")
    
    # File uploader
    st.markdown("### Upload Equipment Data")
    uploaded_file = st.file_uploader(
        "Drop your Excel file here or click to browse",
        type=['xlsx', 'xls'],
        help="Upload an Excel file containing equipment data",
        key="file_uploader"
    )
    
    if uploaded_file is not None:
        try:
            # Display file info
            st.success(f"✅ File uploaded: **{uploaded_file.name}** ({uploaded_file.size / 1024:.2f} KB)")
            
            # Process button
            if st.button("Analyze Equipment", type="primary", use_container_width=True):
                with st.spinner('Analyzing equipment data... This may take a few moments.'):
                    
                    # Create temporary files
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx', mode='wb') as tmp_input:
                        tmp_input.write(uploaded_file.getvalue())
                        input_path = tmp_input.name
                    
                    output_path = tempfile.mktemp(suffix='_disposition_analysis.xlsx')
                    
                    # Progress bar
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    try:
                        # Initialize pipeline
                        status_text.text("Initializing analysis pipeline...")
                        progress_bar.progress(10)
                        
                        pipeline = EquipmentDispositionPipeline(input_path, output_path)
                        
                        # Load data
                        status_text.text("Loading and validating Excel data...")
                        progress_bar.progress(30)
                        
                        # Run analysis
                        status_text.text("Analyzing products and calculating disposition scores...")
                        progress_bar.progress(60)
                        
                        success = pipeline.run_pipeline()
                        
                        progress_bar.progress(90)
                        
                        if success and hasattr(pipeline, 'enriched_data') and pipeline.enriched_data:
                            progress_bar.progress(100)
                            status_text.empty()
                            
                            st.success('Analysis completed successfully')
                            
                            # Store results in session state
                            st.session_state['enriched_data'] = pipeline.enriched_data
                            st.session_state['output_path'] = output_path
                            st.session_state['analysis_complete'] = True
                            
                        else:
                            st.error("❌ Analysis failed. Please check your Excel file format and try again.")
                            logger.error("Pipeline execution failed or no data returned")
                    
                    except Exception as e:
                        st.error(f"❌ Error during analysis: {str(e)}")
                        logger.error(f"Pipeline error: {str(e)}", exc_info=True)
                    
                    finally:
                        # Cleanup temporary input file
                        try:
                            os.unlink(input_path)
                        except:
                            pass
            
            # Display results if analysis is complete
            if st.session_state.get('analysis_complete', False):
                st.markdown("---")
                st.markdown("## Analysis Results")
                
                enriched_data = st.session_state['enriched_data']
                output_path = st.session_state['output_path']
                
                # Summary statistics
                display_summary_statistics(enriched_data)
                
                st.markdown("---")
                
                # Visualizations
                col1, col2 = st.columns(2)
                
                with col1:
                    pie_chart = create_disposition_pie_chart(enriched_data)
                    st.plotly_chart(pie_chart, use_container_width=True)
                
                with col2:
                    value_chart = create_value_distribution_chart(enriched_data)
                    st.plotly_chart(value_chart, use_container_width=True)
                
                # Score distribution
                score_chart = create_score_distribution_chart(enriched_data)
                st.plotly_chart(score_chart, use_container_width=True)
                
                st.markdown("---")
                
                # Detailed results table
                display_detailed_results(enriched_data)
                
                st.markdown("---")
                
                # Download section
                st.markdown("### Download Results")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                
                with col2:
                    try:
                        with open(output_path, 'rb') as f:
                            excel_data = f.read()
                        
                        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                        download_filename = f"disposition_analysis_{timestamp}.xlsx"
                        
                        st.download_button(
                            label="Download Analysis Report",
                            data=excel_data,
                            file_name=download_filename,
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            use_container_width=True
                        )
                        
                        st.caption(f"File will be downloaded as: {download_filename}")
                    
                    except Exception as e:
                        st.error(f"Error preparing download: {str(e)}")
                
                # Option to analyze another file
                st.markdown("---")
                if st.button("Analyze Another File", use_container_width=True):
                    # Clear session state
                    for key in ['enriched_data', 'output_path', 'analysis_complete']:
                        if key in st.session_state:
                            del st.session_state[key]
                    st.rerun()
        
        except Exception as e:
            st.error(f"❌ Error reading file: {str(e)}")
            logger.error(f"File reading error: {str(e)}", exc_info=True)
    
    else:
        # Show example and instructions when no file is uploaded
        st.info("""
        👆 **Get Started:**
        1. Click the upload button above
        2. Select your Excel file with equipment data
        3. Click 'Analyze Equipment' to start the analysis
        4. Review the results and download the detailed report
        """)
        
        with st.expander("📋 Excel File Format Requirements"):
            st.markdown("""
            Your Excel file should contain product information with descriptions. The system supports multiple formats:
            
            **Option 1: Standard Format**
            - Column: `Description` - Contains full product descriptions
            
            **Option 2: Product Description Columns**
            - Columns named with "Product Description" containing equipment details
            
            **What the system extracts:**
            - ✅ Product type (Heavy Equipment, Industrial Electronics, etc.)
            - ✅ Manufacturer and model information
            - ✅ Year of manufacture
            - ✅ Condition and specifications
            - ✅ Weight and dimensions (if available)
            - ✅ Estimated pricing
            """)
        
        with st.expander("🔍 How the Analysis Works"):
            st.markdown("""
            **Step 1: Data Extraction**
            - Reads your Excel file and extracts product descriptions
            - Identifies key attributes using AI and pattern matching
            
            **Step 2: Value Assessment**
            - Categorizes equipment type (Heavy Equipment, Industrial Electronics, etc.)
            - Estimates price range based on equipment type and specifications
            - Assigns value scores (Low, Medium, High)
            
            **Step 3: Storage Cost Analysis**
            - Calculates storage requirements based on weight:
              - Very Bulky: > 10,000 lbs
              - Medium: 2,000-10,000 lbs
              - Low: < 2,000 lbs
            
            **Step 4: Obsolescence Evaluation**
            - Analyzes manufacturing year and condition
            - Identifies potential issues (rust, missing parts, etc.)
            - Assigns obsolescence scores
            
            **Step 5: Disposition Recommendation**
            - Calculates disposition score: D = (0.5×V) - (0.3×S) - (0.2×O)
            - Categorizes into: Resell, Liquidate, or Scrap
            - Provides detailed reasoning for each recommendation
            """)

if __name__ == "__main__":
    main()

