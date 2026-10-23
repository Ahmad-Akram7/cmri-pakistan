import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set high-quality plot style
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['font.size'] = 10

# ----------------------------
# 1. LOAD THE DATA
# ----------------------------
csv_path = r"D:\Professional\CMRI PAPER\Raw\Processed\CMRI_Full_Results.csv"
df = pd.read_csv(csv_path)

# Clean column names (strip whitespace)
df.columns = df.columns.str.strip()

print("🔍 Columns found:")
print(df.columns.tolist())
print("\n" + "="*60)

# ----------------------------
# AUTO-DETECT COLUMN NAMES
# ----------------------------
def find_column(df, possible_names):
    """Find the first matching column name from a list of possibilities."""
    for name in possible_names:
        if name in df.columns:
            return name
    return None

# Find District column
district_col = find_column(df, ['District', 'district', 'adm2_name', 'adm2_name_x', 'admin2Name', 'ADMIN2NAME'])
if district_col is None:
    # Try to find any column with 'adm2' or 'district' in it
    for col in df.columns:
        if 'adm2' in col.lower() or 'district' in col.lower():
            district_col = col
            break

# Find Province column
province_col = find_column(df, ['Province', 'province', 'adm1_name', 'adm1_name_x', 'admin1Name', 'ADMIN1NAME'])
if province_col is None:
    for col in df.columns:
        if 'adm1' in col.lower() or 'province' in col.lower():
            province_col = col
            break

# Find Risk Class column
risk_col = find_column(df, ['Risk_Class', 'RiskClass', 'risk_class', 'risk_classification'])

# Find Component columns
hazard_col = find_column(df, ['Hazard', 'hazard'])
exposure_col = find_column(df, ['Exposure', 'exposure'])
vulnerability_col = find_column(df, ['Vulnerability', 'vulnerability'])
cmri_col = find_column(df, ['CMRI', 'cmri'])

# Find normalized indicator columns
flood_col = find_column(df, ['flood_mean_norm', 'flood_norm'])
drought_col = find_column(df, ['drought_mean_norm', 'drought_norm'])
temp_col = find_column(df, ['temp_mean_norm', 'temp_norm'])
crop_col = find_column(df, ['crop_mean_norm', 'crop_norm', 'cropland_mean_norm'])
pop_col = find_column(df, ['pop_mean_norm', 'pop_norm', 'population_mean_norm'])

print("✅ Column mapping:")
print(f"   District:    {district_col}")
print(f"   Province:    {province_col}")
print(f"   Risk Class:  {risk_col}")
print(f"   Hazard:      {hazard_col}")
print(f"   Exposure:    {exposure_col}")
print(f"   Vulnerability: {vulnerability_col}")
print(f"   CMRI:        {cmri_col}")
print("="*60 + "\n")

# Rename columns for consistency
rename_map = {}
if district_col and district_col != 'District':
    rename_map[district_col] = 'District'
if province_col and province_col != 'Province':
    rename_map[province_col] = 'Province'
if risk_col and risk_col != 'Risk_Class':
    rename_map[risk_col] = 'Risk_Class'
if hazard_col and hazard_col != 'Hazard':
    rename_map[hazard_col] = 'Hazard'
if exposure_col and exposure_col != 'Exposure':
    rename_map[exposure_col] = 'Exposure'
if vulnerability_col and vulnerability_col != 'Vulnerability':
    rename_map[vulnerability_col] = 'Vulnerability'
if cmri_col and cmri_col != 'CMRI':
    rename_map[cmri_col] = 'CMRI'
if flood_col and flood_col != 'flood_mean_norm':
    rename_map[flood_col] = 'flood_mean_norm'
if drought_col and drought_col != 'drought_mean_norm':
    rename_map[drought_col] = 'drought_mean_norm'
if temp_col and temp_col != 'temp_mean_norm':
    rename_map[temp_col] = 'temp_mean_norm'
if crop_col and crop_col != 'crop_mean_norm':
    rename_map[crop_col] = 'crop_mean_norm'
if pop_col and pop_col != 'pop_mean_norm':
    rename_map[pop_col] = 'pop_mean_norm'

df = df.rename(columns=rename_map)

# Ensure numeric columns
num_cols = ['Hazard', 'Exposure', 'Vulnerability', 'CMRI', 
            'flood_mean_norm', 'drought_mean_norm', 'temp_mean_norm', 
            'crop_mean_norm', 'pop_mean_norm']
for col in num_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Drop rows with missing critical values
df = df.dropna(subset=['CMRI', 'Hazard', 'Exposure', 'Vulnerability'])

print(f"✅ Loaded {len(df)} districts.\n")
print(df[['District', 'Province', 'CMRI']].head(10))

# Ensure Risk_Class is categorical with proper order
if 'Risk_Class' in df.columns:
    risk_order = ['Very Low', 'Low', 'Moderate', 'High', 'Very High']
    df['Risk_Class'] = pd.Categorical(df['Risk_Class'], categories=risk_order, ordered=True)

# ----------------------------
# 2. FIGURE 1: Histogram of CMRI Distribution
# ----------------------------
fig, ax = plt.subplots(figsize=(10, 6))
sns.histplot(df['CMRI'], bins=20, kde=True, color='#d73027', alpha=0.7)
ax.axvline(df['CMRI'].mean(), color='red', linestyle='--', label=f'Mean: {df["CMRI"].mean():.3f}')
ax.axvline(df['CMRI'].median(), color='blue', linestyle='--', label=f'Median: {df["CMRI"].median():.3f}')
ax.set_xlabel('CMRI Score')
ax.set_ylabel('Number of Districts')
ax.set_title('Figure 1: Distribution of CMRI Scores Across 160 Districts')
ax.legend()
plt.tight_layout()
plt.savefig('Figure1_CMRI_Distribution.png', dpi=300)
plt.close()
print("✅ Figure 1 saved.")

# ----------------------------
# 3. FIGURE 2: Risk Class Bar Chart
# ----------------------------
if 'Risk_Class' in df.columns:
    fig, ax = plt.subplots(figsize=(10, 6))
    counts = df['Risk_Class'].value_counts().reindex(risk_order, fill_value=0)
    sns.barplot(x=counts.index, y=counts.values, palette='Reds_r', ax=ax)
    ax.set_xlabel('Risk Classification')
    ax.set_ylabel('Number of Districts')
    ax.set_title('Figure 2: Risk Classification Distribution (Quantile Breaks)')
    for i, v in enumerate(counts.values):
        ax.text(i, v + 0.5, str(v), ha='center', fontweight='bold')
    plt.tight_layout()
    plt.savefig('Figure2_Risk_Classes.png', dpi=300)
    plt.close()
    print("✅ Figure 2 saved.")

# ----------------------------
# 4. FIGURE 3: Provincial Comparison (Mean ± SD)
# ----------------------------
prov_stats = df.groupby('Province')['CMRI'].agg(['mean', 'std']).reset_index()
prov_stats = prov_stats.sort_values('mean', ascending=False)
fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(prov_stats['Province'], prov_stats['mean'], yerr=prov_stats['std'], 
       capsize=5, color='steelblue', alpha=0.8)
ax.axhline(df['CMRI'].mean(), color='red', linestyle='--', label=f'National Mean: {df["CMRI"].mean():.3f}')
ax.set_xlabel('Province')
ax.set_ylabel('Mean CMRI (± 1 SD)')
ax.set_title('Figure 3: Provincial CMRI Comparison')
ax.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('Figure3_Provincial_Comparison.png', dpi=300)
plt.close()
print("✅ Figure 3 saved.")

# ----------------------------
# 5. FIGURE 4: Boxplot by Province
# ----------------------------
fig, ax = plt.subplots(figsize=(12, 6))
sns.boxplot(data=df, x='Province', y='CMRI', palette='Set2', ax=ax)
ax.axhline(df['CMRI'].mean(), color='red', linestyle='--', label=f'National Mean: {df["CMRI"].mean():.3f}')
ax.set_xlabel('Province')
ax.set_ylabel('CMRI Score')
ax.set_title('Figure 4: CMRI Distribution by Province')
ax.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('Figure4_Boxplot_Province.png', dpi=300)
plt.close()
print("✅ Figure 4 saved.")

# ----------------------------
# 6. FIGURE 6: Mean Component Contributions by Province
# ----------------------------
prov_comp = df.groupby('Province')[['Hazard', 'Exposure', 'Vulnerability']].mean().reset_index()
prov_comp_melted = prov_comp.melt(id_vars='Province', var_name='Component', value_name='Mean_Score')
fig, ax = plt.subplots(figsize=(12, 6))
sns.barplot(data=prov_comp_melted, x='Province', y='Mean_Score', hue='Component', 
            palette=['#3182bd', '#31a354', '#9e9ac8'], ax=ax)
ax.set_xlabel('Province')
ax.set_ylabel('Mean Normalized Component Score')
ax.set_title('Figure 6: Mean Component Contributions by Province')
ax.legend(title='Component')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('Figure6_Component_Contributions_Province.png', dpi=300)
plt.close()
print("✅ Figure 6 saved.")

# ----------------------------
# 7. FIGURE 10: Top 15 Component Contributions (Stacked)
# ----------------------------
top15 = df.nlargest(15, 'CMRI')
fig, ax = plt.subplots(figsize=(14, 7))
top15_sorted = top15.sort_values('CMRI', ascending=True)
ax.barh(top15_sorted['District'], top15_sorted['Hazard'], label='Hazard', color='#3182bd')
ax.barh(top15_sorted['District'], top15_sorted['Exposure'], left=top15_sorted['Hazard'], label='Exposure', color='#31a354')
ax.barh(top15_sorted['District'], top15_sorted['Vulnerability'], left=top15_sorted['Hazard'] + top15_sorted['Exposure'], label='Vulnerability', color='#9e9ac8')
ax.set_xlabel('Component Score')
ax.set_ylabel('District')
ax.set_title('Figure 10: Component Contributions for Top 15 Risk Districts')
ax.legend()
plt.tight_layout()
plt.savefig('Figure10_Top15_Components_Stacked.png', dpi=300)
plt.close()
print("✅ Figure 10 saved.")

# ----------------------------
# 8. FIGURE 11: Hazard Sub-components (Top 15)
# ----------------------------
fig, ax = plt.subplots(figsize=(14, 7))
top15_sorted[['District', 'flood_mean_norm', 'drought_mean_norm', 'temp_mean_norm']].set_index('District').plot(
    kind='barh', ax=ax, color=['#fdae61', '#d73027', '#4575b4'])
ax.set_xlabel('Normalized Sub-Indicator Score')
ax.set_title('Figure 11: Hazard Sub-Components for Top 15 Risk Districts')
ax.legend(['Flood', 'Drought', 'Temperature'])
plt.tight_layout()
plt.savefig('Figure11_Hazard_Subcomponents_Top15.png', dpi=300)
plt.close()
print("✅ Figure 11 saved.")

# ----------------------------
# 9. FIGURE 12: Exposure Sub-components (Top 15)
# ----------------------------
fig, ax = plt.subplots(figsize=(14, 7))
top15_sorted[['District', 'crop_mean_norm', 'pop_mean_norm']].set_index('District').plot(
    kind='barh', ax=ax, color=['#a1d99b', '#238b45'])
ax.set_xlabel('Normalized Sub-Indicator Score')
ax.set_title('Figure 12: Exposure Sub-Components for Top 15 Risk Districts')
ax.legend(['Cropland', 'Population Density'])
plt.tight_layout()
plt.savefig('Figure12_Exposure_Subcomponents_Top15.png', dpi=300)
plt.close()
print("✅ Figure 12 saved.")

# ----------------------------
# 10. FIGURE 13: Scatter (Hazard vs Vulnerability, colored by CMRI)
# ----------------------------
fig, ax = plt.subplots(figsize=(10, 8))
sc = ax.scatter(df['Hazard'], df['Vulnerability'], c=df['CMRI'], cmap='RdYlGn_r', s=50, edgecolors='k', alpha=0.8)
ax.set_xlabel('Hazard')
ax.set_ylabel('Vulnerability')
ax.set_title('Figure 13: Hazard vs Vulnerability (Color = CMRI)')
# Label outliers
top_outliers = df.nlargest(5, 'CMRI')[['District', 'Hazard', 'Vulnerability']]
for i, row in top_outliers.iterrows():
    ax.annotate(row['District'], (row['Hazard'], row['Vulnerability']), fontsize=8, fontweight='bold')
plt.colorbar(sc, label='CMRI Score')
plt.tight_layout()
plt.savefig('Figure13_Scatter_Hazard_vs_Vuln.png', dpi=300)
plt.close()
print("✅ Figure 13 saved.")

# ----------------------------
# 11. FIGURE 14: Correlation Heatmap
# ----------------------------

corr_vars = [
    'Hazard',
    'Exposure',
    'Vulnerability',
    'CMRI',
    'flood_mean_norm',
    'drought_mean_norm',
    'temp_mean_norm',
    'crop_mean_norm',
    'pop_mean_norm'
]

# Only include columns that actually exist
corr_vars = [v for v in corr_vars if v in df.columns]

# Calculate correlation matrix
corr_data = df[corr_vars].dropna()
corr_matrix = corr_data.corr()

# -----------------------------------------
# Clean, publication-ready display labels
# -----------------------------------------
display_labels = {
    'Hazard': 'Hazard',
    'Exposure': 'Exposure',
    'Vulnerability': 'Vulnerability',
    'CMRI': 'CMRI',
    'flood_mean_norm': 'Flood',
    'drought_mean_norm': 'Drought',
    'temp_mean_norm': 'Temperature',
    'crop_mean_norm': 'Cropland',
    'pop_mean_norm': 'Population Density'
}

# Rename ONLY the labels displayed on the figure
corr_matrix_display = corr_matrix.rename(
    index=display_labels,
    columns=display_labels
)

# -----------------------------------------
# Create figure
# -----------------------------------------
fig, ax = plt.subplots(figsize=(11, 9))

sns.heatmap(
    corr_matrix_display,
    annot=True,
    fmt='.2f',
    cmap='coolwarm',
    center=0,
    vmin=-1,
    vmax=1,
    linewidths=0.8,
    linecolor='white',
    square=True,
    ax=ax,
    cbar_kws={
        'label': 'Pearson Correlation Coefficient',
        'shrink': 0.85
    }
)

# -----------------------------------------
# Clean axis labels
# -----------------------------------------
ax.set_xlabel('')
ax.set_ylabel('')

# X-axis labels
ax.set_xticklabels(
    ax.get_xticklabels(),
    rotation=45,
    ha='right',
    fontsize=10
)

# Y-axis labels
ax.set_yticklabels(
    ax.get_yticklabels(),
    rotation=0,
    fontsize=10
)

# -----------------------------------------
# Figure title
# -----------------------------------------
ax.set_title(
    'Figure 14: Correlation Matrix of CMRI and Components',
    fontsize=14,
    pad=15
)

# Improve layout
plt.tight_layout()

# Save
plt.savefig(
    'Figure14_Correlation_Heatmap.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()

print("✅ Figure 14 saved.")
# ----------------------------
# 12. FIGURE 15: 3-Panel Scatter (CMRI vs H, E, V)
# ----------------------------
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

sns.regplot(data=df, x='Hazard', y='CMRI', ax=axes[0], scatter_kws={'alpha':0.5})
axes[0].set_title(f'CMRI vs Hazard (r = {df["Hazard"].corr(df["CMRI"]):.3f})')
axes[0].set_xlabel('Hazard')

sns.regplot(data=df, x='Exposure', y='CMRI', ax=axes[1], scatter_kws={'alpha':0.5})
axes[1].set_title(f'CMRI vs Exposure (r = {df["Exposure"].corr(df["CMRI"]):.3f})')
axes[1].set_xlabel('Exposure')

sns.regplot(data=df, x='Vulnerability', y='CMRI', ax=axes[2], scatter_kws={'alpha':0.5})
axes[2].set_title(f'CMRI vs Vulnerability (r = {df["Vulnerability"].corr(df["CMRI"]):.3f})')
axes[2].set_xlabel('Vulnerability')

fig.suptitle('Figure 15: CMRI Plotted Against Each Component', fontsize=14)
plt.tight_layout()
plt.savefig('Figure15_CMRI_vs_Components.png', dpi=300)
plt.close()
print("✅ Figure 15 saved.")

print("\n🎉 All 11 figures generated successfully!")
print(f"📁 Check your folder: D:\\Professional\\CMRI PAPER\\Graphs\\")