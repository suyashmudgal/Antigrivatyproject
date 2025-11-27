def generate_summary(df, types, stats, missing_info, outliers):
    """Generates a plain English summary of the dataset."""
    summary = []
    
    # Basic Info
    summary.append(f"The dataset contains **{stats['rows']} rows** and **{stats['columns']} columns**.")
    summary.append(f"It has **{len(types['numeric'])} numerical** features and **{len(types['categorical'])} categorical** features.")
    
    # Duplicates
    if stats['duplicates'] > 0:
        summary.append(f"⚠️ There are **{stats['duplicates']} duplicate rows** that you might want to remove.")
    else:
        summary.append("✅ No duplicate rows found.")
        
    # Missing Values
    high_missing = missing_info[missing_info['Percentage'] > 30]
    if not high_missing.empty:
        summary.append(f"⚠️ The following columns have high missing values (>30%): **{', '.join(high_missing.index.tolist())}**. Consider dropping them or using advanced imputation.")
    elif missing_info['Missing Values'].sum() > 0:
        summary.append("ℹ️ There are some missing values, but nothing critical (>30%).")
    else:
        summary.append("✅ The dataset is clean with no missing values.")
        
    # Outliers
    outlier_cols = [col for col, count in outliers.items() if count > 0]
    if outlier_cols:
        summary.append(f"⚠️ Outliers detected in **{len(outlier_cols)}** columns: {', '.join(outlier_cols[:5])}{'...' if len(outlier_cols)>5 else ''}. Check distributions.")
        
    return "\n\n".join(summary)
