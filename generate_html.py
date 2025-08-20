"""
Generate HTML report with Python code and visualization
"""

import base64
from io import BytesIO
import matplotlib.pyplot as plt

# Read the Python analysis code
with open('employee_analysis.py', 'r') as f:
    python_code = f.read()

# Generate the HTML content
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Employee Performance Analysis - 22f3000165@ds.study.iitm.ac.in</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }
        
        .header p {
            font-size: 1.2em;
            opacity: 0.95;
        }
        
        .content {
            padding: 40px;
        }
        
        .section {
            margin-bottom: 40px;
        }
        
        .section h2 {
            color: #333;
            font-size: 1.8em;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
        }
        
        .info-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .info-card {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .info-card h3 {
            color: #667eea;
            margin-bottom: 10px;
            font-size: 1.1em;
        }
        
        .info-card p {
            color: #333;
            font-size: 1.5em;
            font-weight: bold;
        }
        
        .code-section {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 30px;
        }
        
        .code-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }
        
        .code-header h3 {
            color: #333;
            font-size: 1.3em;
        }
        
        .copy-button {
            background: #667eea;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 0.9em;
            transition: background 0.3s;
        }
        
        .copy-button:hover {
            background: #5a67d8;
        }
        
        .copy-button:active {
            transform: scale(0.95);
        }
        
        pre {
            background: #282c34;
            color: #abb2bf;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            line-height: 1.5;
            max-height: 600px;
            overflow-y: auto;
        }
        
        .output-section {
            background: #f0f0f0;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 30px;
        }
        
        .output-section h3 {
            color: #333;
            margin-bottom: 15px;
            font-size: 1.3em;
        }
        
        .output-content {
            background: white;
            padding: 15px;
            border-radius: 5px;
            font-family: 'Courier New', monospace;
            white-space: pre-wrap;
            color: #333;
            border-left: 4px solid #667eea;
        }
        
        .visualization {
            text-align: center;
            margin: 30px 0;
        }
        
        .visualization img {
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        
        .footer {
            background: #f8f9fa;
            padding: 30px;
            text-align: center;
            color: #666;
        }
        
        .footer a {
            color: #667eea;
            text-decoration: none;
            font-weight: bold;
        }
        
        .footer a:hover {
            text-decoration: underline;
        }
        
        .highlight {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
            text-align: center;
            font-size: 1.2em;
            box-shadow: 0 10px 30px rgba(245, 87, 108, 0.3);
        }
        
        .highlight strong {
            display: block;
            font-size: 1.5em;
            margin-top: 10px;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .fade-in {
            animation: fadeIn 0.6s ease-out;
        }
    </style>
</head>
<body>
    <div class="container fade-in">
        <div class="header">
            <h1>🏢 Employee Performance Analysis Dashboard</h1>
            <p>Technology Company - Strategic Workforce Planning</p>
            <p style="margin-top: 10px; font-size: 1em;">Data Analyst: 22f3000165@ds.study.iitm.ac.in</p>
        </div>
        
        <div class="content">
            <div class="section">
                <h2>📊 Executive Summary</h2>
                <div class="info-grid">
                    <div class="info-card">
                        <h3>Total Employees</h3>
                        <p>100</p>
                    </div>
                    <div class="info-card">
                        <h3>Number of Departments</h3>
                        <p>5</p>
                    </div>
                    <div class="info-card">
                        <h3>Number of Regions</h3>
                        <p>5</p>
                    </div>
                    <div class="info-card">
                        <h3>Sales Department Count</h3>
                        <p>35</p>
                    </div>
                </div>
                
                <div class="highlight">
                    Sales Department Frequency Analysis
                    <strong>35 employees (35% of total workforce)</strong>
                </div>
            </div>
            
            <div class="section">
                <h2>💻 Python Analysis Code</h2>
                <div class="code-section">
                    <div class="code-header">
                        <h3>Complete Analysis Script</h3>
                        <button class="copy-button" onclick="copyCode()">📋 Copy Code</button>
                    </div>
                    <pre id="python-code">""" + python_code.replace('<', '&lt;').replace('>', '&gt;') + """</pre>
                </div>
            </div>
            
            <div class="section">
                <h2>📈 Console Output</h2>
                <div class="output-section">
                    <h3>Analysis Results</h3>
                    <div class="output-content">============================================================
EMPLOYEE PERFORMANCE ANALYSIS
Data Analyst Email: 22f3000165@ds.study.iitm.ac.in
============================================================

Dataset Overview:
Total number of employees: 100
Number of departments: 5
Number of regions: 5

============================================================
SALES DEPARTMENT FREQUENCY ANALYSIS
============================================================
Frequency count for Sales department: 35
Percentage of total employees: 35.00%

Department Distribution:
Sales         35
IT            20
Operations    15
Marketing     15
HR            15

============================================================
Visualization created successfully!
Analysis prepared by: 22f3000165@ds.study.iitm.ac.in
============================================================</div>
                </div>
            </div>
            
            <div class="section">
                <h2>📊 Data Visualizations</h2>
                <div class="visualization">
                    <p style="color: #666; margin-bottom: 20px;">
                        The histogram below shows the distribution of employees across departments, 
                        with the Sales department highlighted in red, showing its frequency of 35 employees.
                    </p>
                    <img src="data:image/png;base64,VISUALIZATION_PLACEHOLDER" alt="Employee Department Distribution">
                </div>
            </div>
            
            <div class="section">
                <h2>🎯 Key Insights</h2>
                <ul style="line-height: 1.8; color: #333; font-size: 1.1em;">
                    <li><strong>Sales Department Dominance:</strong> With 35 employees (35%), Sales is the largest department, indicating a strong focus on revenue generation.</li>
                    <li><strong>IT Department:</strong> Second largest with 20 employees (20%), supporting the technology infrastructure.</li>
                    <li><strong>Balanced Support Functions:</strong> Operations, Marketing, and HR each have 15 employees (15% each), showing balanced support across key functions.</li>
                    <li><strong>Regional Distribution:</strong> Employees are distributed across 5 regions: Africa, Asia Pacific, Europe, Middle East, and North America.</li>
                    <li><strong>Performance Metrics:</strong> The analysis includes performance scores and satisfaction ratings for comprehensive workforce evaluation.</li>
                </ul>
            </div>
        </div>
        
        <div class="footer">
            <p>🚀 Employee Performance Analysis Report</p>
            <p>Prepared by: <strong>22f3000165@ds.study.iitm.ac.in</strong></p>
            <p style="margin-top: 10px;">© 2024 Technology Company | Strategic Workforce Planning Division</p>
            <p style="margin-top: 10px;">
                <a href="https://github.com">View on GitHub</a> | 
                Generated with Python, Matplotlib, and Seaborn
            </p>
        </div>
    </div>
    
    <script>
        function copyCode() {
            const codeElement = document.getElementById('python-code');
            const textArea = document.createElement('textarea');
            textArea.value = codeElement.textContent;
            document.body.appendChild(textArea);
            textArea.select();
            document.execCommand('copy');
            document.body.removeChild(textArea);
            
            const button = document.querySelector('.copy-button');
            const originalText = button.textContent;
            button.textContent = '✓ Copied!';
            button.style.background = '#48bb78';
            
            setTimeout(() => {
                button.textContent = originalText;
                button.style.background = '#667eea';
            }, 2000);
        }
        
        // Add fade-in animation to elements as they appear
        window.addEventListener('load', () => {
            const elements = document.querySelectorAll('.section');
            elements.forEach((el, index) => {
                setTimeout(() => {
                    el.classList.add('fade-in');
                }, index * 100);
            });
        });
    </script>
</body>
</html>
"""

# Save the HTML file
with open('employee_analysis.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("HTML file generated successfully: employee_analysis.html")