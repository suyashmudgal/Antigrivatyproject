
# AI Data Explorer MVP 🔍

An industry-level AI Data Explorer built with Streamlit. This application allows users to upload CSV datasets and automatically perform a complete Exploratory Data Analysis (EDA) pipeline with deep, human-readable insights.

## Features 🚀

- **📂 Data Upload & Preview:** Support for CSV files with automatic type detection.
- **📊 Data Overview:** Basic statistics, missing values, and data types.
- **📈 Univariate Analysis:** Histograms, box plots, violin plots, and count plots.
- **🔗 Bivariate & Multivariate Analysis:** Correlation heatmaps, scatter plots, and pair plots.
- **📉 Outlier Detection:** IQR-based outlier detection and visualization.
- **📝 Intelligent Insights:** Automated summary reports and health checks.
- **🎨 Premium UI:** Dark theme, responsive layout, and interactive Plotly charts.

## Installation 🛠️

1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the application:
    ```bash
    streamlit run app.py
    ```

## Project Structure 📁

```
Antigrivatyproject/
├── .streamlit/       # Streamlit configuration
├── assets/           # Custom CSS and assets
├── pages/            # Multi-page application modules
├── utils/            # Utility functions (Data loader, Analysis, UI)
├── app.py            # Main entry point
└── requirements.txt  # Project dependencies
```

## Technologies Used 💻

- **Streamlit:** Web framework
- **Pandas:** Data manipulation
- **Plotly:** Interactive visualizations
- **Seaborn/Matplotlib:** Static visualizations
- **Scipy:** Statistical analysis
