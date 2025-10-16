# Equipment Disposition Analysis

A professional web application for analyzing industrial equipment and providing intelligent disposition recommendations (Resell, Liquidate, or Scrap) based on value, storage costs, and obsolescence.

## 🎯 Features

- **Web Interface**: Modern Streamlit-based UI for easy file uploads and analysis
- **Smart Analysis**: Rule-based extraction of equipment specifications
- **Multi-Factor Scoring**: Analyzes value, storage costs, and obsolescence
- **Disposition Recommendations**: Automated categorization into Resell, Liquidate, or Scrap
- **Interactive Visualizations**: Charts and graphs for better insights
- **Excel Export**: Comprehensive analysis reports in Excel format

## 📊 Analysis Methodology

The system uses a sophisticated scoring algorithm:

**D = (0.5 × Value) - (0.3 × Storage) - (0.2 × Obsolescence)**

### Value Assessment
Equipment is categorized based on type and estimated price:
- Heavy Equipment: <$15k (Low), $15k-50k (Medium), >$50k (High)
- Industrial Electronics: <$2k (Low), $2k-8k (Medium), >$8k (High)
- Batteries/Energy: <$5k (Low), $5k-20k (Medium), >$20k (High)
- Sensors/Small Parts: <$500 (Low), $500-2k (Medium), >$2k (High)

### Storage Cost Analysis
Based on equipment weight:
- Very Bulky (S=1): >10,000 lbs
- Medium (S=0.5): 2,000-10,000 lbs
- Low (S=0.1): <2,000 lbs

### Obsolescence Evaluation
Based on year and condition:
- High (O=1): Year <2000 or poor condition
- Medium (O=0.5): Year 2000-2015
- Low (O=0): Year >2015 and good condition

### Disposition Categories
- **Resell (D ≥ 0.4)**: High value equipment worth holding for marketplace
- **Liquidate (0 ≤ D < 0.4)**: Medium value, quick sale recommended
- **Scrap (D < 0)**: Low value or high storage costs

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/equipment-disposition-analysis.git
cd equipment-disposition-analysis
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser to `http://localhost:8501`

## 📁 Project Structure

```
equipment-disposition-analysis/
├── app.py                      # Main Streamlit web application
├── main.py                     # Analysis pipeline orchestrator
├── data_loader.py              # Excel file loading and validation
├── price_categorizer.py        # Value assessment logic
├── storage_calculator.py       # Storage cost analysis
├── condition_analyzer.py       # Obsolescence evaluation
├── disposition_scorer.py       # Core scoring algorithm
├── excel_exporter.py          # Results export functionality
├── excel_updater.py           # In-place Excel updates
├── requirements.txt           # Python dependencies
├── .streamlit/
│   └── config.toml           # Streamlit configuration
└── README.md                 # This file
```

## 💻 Usage

### Web Interface

1. **Upload**: Drag and drop your Excel file or click to browse
2. **Analyze**: Click "Analyze Equipment" button
3. **Review**: View interactive charts and detailed results
4. **Download**: Get comprehensive Excel report

### Command Line

```bash
python main.py input_file.xlsx output_file.xlsx
```

## 📋 Excel File Format

Your Excel file should contain equipment data with descriptions. Supported formats:

**Option 1: Standard Format**
```
| Description                                          |
|-----------------------------------------------------|
| 2015 Caterpillar 320E Excavator, excellent, 5000hr |
```

**Option 2: Product Description Columns**
```
| Product Description 1                | Product Description 2                |
|-------------------------------------|-------------------------------------|
| 2015 Caterpillar 320E Excavator... | Allen-Bradley PLC controller...     |
```

## 🎨 Screenshots

The application features:
- Clean, professional enterprise UI
- Interactive charts and visualizations
- Real-time progress indicators
- Comprehensive data tables
- One-click report downloads

## 🔧 Configuration

### Optional: Google API Integration

For enhanced specification enrichment, add Google API credentials:

1. Create `.env` file:
```env
GOOGLE_API_KEY=your_api_key
GOOGLE_CSE_ID=your_search_engine_id
```

2. Get credentials from:
   - [Google Cloud Console](https://console.cloud.google.com/)
   - [Custom Search Engine](https://programmablesearchengine.google.com/)

**Note**: The system works without API keys using rule-based extraction.

## 🧪 Example Analysis

**Input**: Industrial Electric Motor, 2018, 800 lbs, good condition

**Analysis**:
- Equipment Type: Industrial Electronics
- Estimated Price: $12,000 (High Value)
- Storage Cost: Low (800 lbs)
- Obsolescence: Low (2018, good)
- **Score: 0.47 → RESELL**

## 📊 Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python 3.11+
- **Data Processing**: Pandas
- **Visualizations**: Plotly
- **Excel I/O**: openpyxl

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is part of the DynaPrice Internship program.

## 👥 Authors

- DynaPrice Analytics Team

## 🙏 Acknowledgments

- Built as part of DynaPrice Internship 2025
- Designed for equipment liquidation and asset management

## 📞 Support

For questions or issues, please open an issue on GitHub.

---

**DynaPrice Analytics Platform | v1.0**

