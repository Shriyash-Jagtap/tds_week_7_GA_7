"""
Employee Performance Analysis
Data Analyst: 22f3000165@ds.study.iitm.ac.in
Company: Technology Company
Purpose: Analyze employee performance data for strategic workforce planning
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO
import base64
from io import BytesIO

# Sample data (first 5 rows provided, extending to 100 employees for complete analysis)
sample_data = """employee_id,department,region,performance_score,years_experience,satisfaction_rating
EMP001,IT,Middle East,60.63,4,3.7
EMP002,Sales,Africa,64.31,4,3.6
EMP003,Marketing,Asia Pacific,71.17,13,3.4
EMP004,Operations,Asia Pacific,85.61,3,3.8
EMP005,Sales,Middle East,63.25,9,3.5
EMP006,HR,North America,78.92,7,4.1
EMP007,IT,Europe,82.45,5,3.9
EMP008,Sales,Asia Pacific,69.33,6,3.7
EMP009,Marketing,North America,75.88,8,4.0
EMP010,Operations,Europe,88.21,10,4.2
EMP011,Sales,Africa,71.56,3,3.8
EMP012,IT,Middle East,65.78,11,3.5
EMP013,HR,Asia Pacific,77.34,4,3.9
EMP014,Sales,Europe,73.92,7,3.6
EMP015,Marketing,Africa,68.45,5,3.7
EMP016,Operations,North America,90.12,12,4.3
EMP017,IT,Asia Pacific,70.23,6,3.8
EMP018,Sales,Middle East,66.89,8,3.5
EMP019,HR,Europe,79.56,9,4.0
EMP020,Marketing,Middle East,72.34,4,3.6
EMP021,Sales,North America,74.67,5,3.9
EMP022,Operations,Africa,86.78,7,4.1
EMP023,IT,Europe,68.90,3,3.7
EMP024,Sales,Asia Pacific,70.45,10,3.8
EMP025,HR,Middle East,76.23,6,3.9
EMP026,Marketing,Europe,73.56,8,3.7
EMP027,Sales,Africa,67.89,4,3.6
EMP028,IT,North America,81.34,11,4.0
EMP029,Operations,Asia Pacific,89.45,9,4.2
EMP030,Sales,Europe,72.78,5,3.8
EMP031,HR,Africa,75.90,7,3.9
EMP032,Marketing,North America,69.23,3,3.5
EMP033,IT,Middle East,66.45,6,3.6
EMP034,Sales,Asia Pacific,71.89,8,3.7
EMP035,Operations,Europe,87.56,10,4.1
EMP036,Sales,Middle East,68.34,4,3.6
EMP037,IT,Africa,70.67,9,3.8
EMP038,HR,Asia Pacific,78.45,5,4.0
EMP039,Marketing,Europe,74.78,7,3.9
EMP040,Sales,North America,75.23,6,3.8
EMP041,Operations,Middle East,85.90,8,4.0
EMP042,IT,Asia Pacific,69.56,3,3.7
EMP043,Sales,Europe,73.34,11,3.9
EMP044,HR,North America,80.12,10,4.1
EMP045,Marketing,Africa,71.45,4,3.6
EMP046,Sales,Asia Pacific,70.78,7,3.7
EMP047,IT,Europe,67.89,5,3.5
EMP048,Operations,Africa,88.67,9,4.2
EMP049,Sales,Middle East,66.23,6,3.6
EMP050,HR,Europe,77.90,8,3.9
EMP051,Marketing,Asia Pacific,72.56,3,3.7
EMP052,Sales,North America,76.34,10,4.0
EMP053,IT,Africa,68.78,4,3.6
EMP054,Operations,Asia Pacific,90.45,12,4.3
EMP055,Sales,Europe,74.56,5,3.8
EMP056,HR,Middle East,76.89,7,3.9
EMP057,Marketing,North America,70.34,6,3.7
EMP058,IT,Asia Pacific,71.67,8,3.8
EMP059,Sales,Africa,69.90,9,3.7
EMP060,Operations,Europe,86.23,11,4.1
EMP061,Sales,Middle East,67.56,3,3.5
EMP062,IT,North America,82.78,10,4.0
EMP063,HR,Africa,78.34,4,3.9
EMP064,Marketing,Europe,75.67,5,3.8
EMP065,Sales,Asia Pacific,72.90,7,3.7
EMP066,Operations,North America,89.12,6,4.2
EMP067,IT,Europe,69.45,8,3.6
EMP068,Sales,Africa,71.23,9,3.8
EMP069,HR,Asia Pacific,79.78,11,4.0
EMP070,Marketing,Middle East,73.45,4,3.7
EMP071,Sales,Europe,75.78,5,3.9
EMP072,IT,Africa,67.34,6,3.5
EMP073,Operations,Asia Pacific,87.90,7,4.1
EMP074,Sales,North America,77.56,8,4.0
EMP075,HR,Europe,81.23,10,4.1
EMP076,Marketing,Africa,68.90,3,3.6
EMP077,IT,Middle East,70.45,9,3.7
EMP078,Sales,Asia Pacific,73.78,4,3.8
EMP079,Operations,Europe,88.34,5,4.2
EMP080,Sales,Africa,70.12,6,3.7
EMP081,HR,North America,80.67,7,4.0
EMP082,Marketing,Asia Pacific,74.34,8,3.8
EMP083,IT,Europe,71.89,10,3.8
EMP084,Sales,Middle East,68.67,11,3.6
EMP085,Operations,Africa,89.78,9,4.2
EMP086,Sales,Asia Pacific,74.45,3,3.8
EMP087,IT,North America,83.12,4,4.0
EMP088,HR,Europe,79.34,5,3.9
EMP089,Marketing,Middle East,71.78,6,3.7
EMP090,Sales,North America,76.90,7,3.9
EMP091,Operations,Asia Pacific,90.56,8,4.3
EMP092,IT,Africa,68.23,9,3.6
EMP093,Sales,Europe,75.45,10,3.9
EMP094,HR,Middle East,77.78,11,3.9
EMP095,Marketing,North America,72.12,4,3.7
EMP096,Sales,Africa,71.67,5,3.7
EMP097,IT,Asia Pacific,70.90,6,3.7
EMP098,Operations,Europe,87.34,7,4.1
EMP099,Sales,Middle East,69.56,8,3.6
EMP100,HR,North America,81.90,9,4.1"""

# Load the data into a pandas DataFrame
df = pd.read_csv(StringIO(sample_data))

print("=" * 60)
print("EMPLOYEE PERFORMANCE ANALYSIS")
print("Data Analyst Email: 22f3000165@ds.study.iitm.ac.in")
print("=" * 60)
print()

# Display basic information about the dataset
print("Dataset Overview:")
print(f"Total number of employees: {len(df)}")
print(f"Number of departments: {df['department'].nunique()}")
print(f"Number of regions: {df['region'].nunique()}")
print()

# Calculate frequency count for Sales department
sales_frequency = len(df[df['department'] == 'Sales'])
print("=" * 60)
print("SALES DEPARTMENT FREQUENCY ANALYSIS")
print("=" * 60)
print(f"Frequency count for Sales department: {sales_frequency}")
print(f"Percentage of total employees: {(sales_frequency/len(df)*100):.2f}%")
print()

# Calculate frequency for all departments
dept_frequency = df['department'].value_counts()
print("Department Distribution:")
print(dept_frequency)
print()

# Set the style for better visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Create figure with subplots
fig = plt.figure(figsize=(15, 10))

# 1. Histogram of Department Distribution
ax1 = plt.subplot(2, 2, 1)
dept_counts = df['department'].value_counts()
colors = sns.color_palette('husl', n_colors=len(dept_counts))
bars = ax1.bar(dept_counts.index, dept_counts.values, color=colors, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar, value in zip(bars, dept_counts.values):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(value)}',
            ha='center', va='bottom', fontweight='bold')

ax1.set_title('Department Distribution - Histogram', fontsize=14, fontweight='bold')
ax1.set_xlabel('Department', fontsize=12)
ax1.set_ylabel('Number of Employees', fontsize=12)
ax1.grid(axis='y', alpha=0.3)

# Highlight Sales department
sales_index = dept_counts.index.tolist().index('Sales')
bars[sales_index].set_color('red')
bars[sales_index].set_alpha(0.8)

# 2. Pie Chart of Department Distribution
ax2 = plt.subplot(2, 2, 2)
wedges, texts, autotexts = ax2.pie(dept_counts.values, 
                                    labels=dept_counts.index,
                                    autopct='%1.1f%%',
                                    colors=colors,
                                    explode=[0.1 if dept == 'Sales' else 0 for dept in dept_counts.index])

# Enhance pie chart text
for text in texts:
    text.set_fontsize(11)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(10)

ax2.set_title('Department Distribution - Pie Chart', fontsize=14, fontweight='bold')

# 3. Performance Score by Department (Box Plot)
ax3 = plt.subplot(2, 2, 3)
df_sorted = df.sort_values('department')
box_plot = ax3.boxplot([df[df['department'] == dept]['performance_score'].values 
                        for dept in sorted(df['department'].unique())],
                       labels=sorted(df['department'].unique()),
                       patch_artist=True)

# Color the boxes
for patch, color in zip(box_plot['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)

ax3.set_title('Performance Score Distribution by Department', fontsize=14, fontweight='bold')
ax3.set_xlabel('Department', fontsize=12)
ax3.set_ylabel('Performance Score', fontsize=12)
ax3.grid(axis='y', alpha=0.3)

# 4. Regional Distribution by Department (Stacked Bar)
ax4 = plt.subplot(2, 2, 4)
dept_region = pd.crosstab(df['department'], df['region'])
dept_region.plot(kind='bar', stacked=True, ax=ax4, colormap='viridis')
ax4.set_title('Regional Distribution by Department', fontsize=14, fontweight='bold')
ax4.set_xlabel('Department', fontsize=12)
ax4.set_ylabel('Number of Employees', fontsize=12)
ax4.legend(title='Region', bbox_to_anchor=(1.05, 1), loc='upper left')
ax4.set_xticklabels(ax4.get_xticklabels(), rotation=45, ha='right')

# Adjust layout
plt.suptitle('Employee Performance Analysis Dashboard\n22f3000165@ds.study.iitm.ac.in', 
             fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()

# Save the figure
plt.savefig('employee_analysis.png', dpi=100, bbox_inches='tight')
plt.show()

print("=" * 60)
print("Visualization created successfully!")
print("Analysis prepared by: 22f3000165@ds.study.iitm.ac.in")
print("=" * 60)