# 🏭 Equipment Disposition Analysis - Streamlit App

A user-friendly web interface for analyzing equipment and getting AI-powered disposition recommendations (Resell, Liquidate, or Scrap).

## 🚀 Quick Start

### Run Locally

1. **Install Dependencies:**
```bash
pip3 install -r requirements.txt
```

2. **Run the Streamlit App:**
```bash
streamlit run app.py
```

3. **Open Your Browser:**
The app will automatically open at `http://localhost:8501`

## 📋 How to Use

1. **Upload Excel File:**
   - Click the upload button or drag & drop your Excel file
   - Supported formats: `.xlsx`, `.xls`
   - File can contain product descriptions in various formats

2. **Analyze:**
   - Click "🚀 Analyze Equipment" button
   - Wait for the analysis to complete (usually 10-30 seconds)

3. **Review Results:**
   - View summary statistics and charts
   - See disposition breakdown (Resell/Liquidate/Scrap)
   - Check detailed product analysis table

4. **Download Report:**
   - Click "📥 Download Disposition Analysis Report"
   - Get a detailed Excel file with all analysis results

## 📊 Features

### Summary Dashboard
- Total products analyzed
- Breakdown by disposition category
- Total estimated value
- Average disposition scores

### Visualizations
- **Pie Chart:** Disposition distribution
- **Bar Chart:** Value category distribution
- **Histogram:** Score distribution with thresholds

### Detailed Analysis Table
- Product ID and type
- Disposition recommendation
- Disposition score
- Estimated price
- Value category
- Storage category
- Condition assessment

## 🎯 Disposition Logic

The system uses a sophisticated scoring algorithm:

**Formula:** `D = (0.5×V) - (0.3×S) - (0.2×O)`

Where:
- **V (Value):** Based on equipment type and estimated price
- **S (Storage):** Based on weight and physical size
- **O (Obsolescence):** Based on year and condition

**Categories:**
- **Resell (D ≥ 0.4):** High value, worth holding for marketplace
- **Liquidate (0 ≤ D < 0.4):** Medium value, quick sale recommended
- **Scrap (D < 0):** Low value or high storage costs

## 📁 Excel File Format

Your Excel file should contain product descriptions. The system supports:

### Standard Format
```
| Description |
|-------------|
| 2015 Caterpillar 320E Excavator, excellent condition, 5000 hours |
| Allen-Bradley PLC controller, model 1756-L73, new in box |
```

### Product Description Columns
```
| Product Description 1 | Product Description 2 |
|-----------------------|------------------------|
| 2015 Caterpillar...   | Allen-Bradley PLC...   |
```

The system automatically extracts:
- Product type
- Manufacturer and model
- Year of manufacture
- Condition
- Specifications
- Weight (if mentioned)

## 🛠️ Configuration

### Optional: Google API (for enhanced enrichment)
If you want to enable Google Search enrichment for specifications:

1. Create `.env` file:
```env
GOOGLE_API_KEY=your_google_api_key
GOOGLE_CSE_ID=your_custom_search_engine_id
```

2. Get API keys from:
   - [Google Cloud Console](https://console.cloud.google.com/)
   - [Custom Search Engine](https://programmablesearchengine.google.com/)

**Note:** The system works without API keys using rule-based extraction.

## 🎨 Customization

### Theme Colors
Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor="#1f77b4"  # Change primary color
backgroundColor="#ffffff"
secondaryBackgroundColor="#f0f2f6"
```

### Upload Size Limit
Edit `.streamlit/config.toml`:
```toml
[server]
maxUploadSize=200  # Maximum file size in MB
```

## 🌐 Deploy to Cloud

### Streamlit Cloud (Free)

1. **Push to GitHub:**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin YOUR_REPO_URL
git push -u origin main
```

2. **Deploy:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file: `app.py`
   - Click "Deploy"

3. **Your app will be live at:**
   `https://your-username-repo-name.streamlit.app`

### Other Deployment Options
- **Heroku:** Use `setup.sh` and `Procfile`
- **AWS/Azure/GCP:** Deploy as web service
- **Docker:** Containerize the app

## 🐛 Troubleshooting

### "Module not found" errors
```bash
pip3 install -r requirements.txt
```

### "Port already in use"
```bash
streamlit run app.py --server.port 8502
```

### Large file upload issues
Edit `.streamlit/config.toml` and increase `maxUploadSize`

### Analysis fails
- Check Excel file format
- Ensure descriptions contain enough information
- Check logs in `equipment_disposition.log`

## 📞 Support

For issues or questions:
- Check logs: `equipment_disposition.log`
- Review Excel file format requirements
- Ensure all dependencies are installed

## 🔄 Version History

**Version 1.0** (Current)
- Initial release
- Drag & drop file upload
- Real-time analysis
- Interactive charts
- Downloadable results

## 📄 License

© 2025 DynaPrice Internship Project

