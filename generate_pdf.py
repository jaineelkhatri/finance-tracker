from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
import os

def generate_pdf():
    doc = SimpleDocTemplate("Project_Report_and_Viva_Questions.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = styles['Heading1']
    title_style.alignment = TA_CENTER
    heading_style = styles['Heading2']
    normal_style = styles['Normal']
    normal_style.alignment = TA_JUSTIFY
    
    question_style = ParagraphStyle(
        'Question',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        spaceAfter=6,
    )
    answer_style = ParagraphStyle(
        'Answer',
        parent=styles['Normal'],
        fontName='Helvetica',
        leftIndent=20,
        spaceAfter=12,
    )

    story = []

    # Title
    story.append(Paragraph("Personal Finance Tracker", title_style))
    story.append(Paragraph("Project Report & Viva Preparation", title_style))
    story.append(Spacer(1, 20))

    # Project Overview
    story.append(Paragraph("1. Project Overview", heading_style))
    story.append(Paragraph("The Personal Finance Tracker is a web-based application built with Django that allows users to manage their personal finances effectively by tracking their income and expenses. It provides intuitive visualizations, seamless data management, and a responsive user interface.", normal_style))
    story.append(Spacer(1, 12))

    # Key Features
    story.append(Paragraph("2. Key Features", heading_style))
    features = [
        "User Authentication (Secure Login/Signup).",
        "CRUD Operations for Transactions (Create, Read, Update, Delete).",
        "Interactive Dashboard with Plotly charts (Income vs Expense bar chart, Category pie charts).",
        "Advanced filtering and pagination of transaction records.",
        "Export transactions to CSV for external use.",
        "Import transactions from CSV with intelligent date parsing and specific column mapping (date, type, category, amount).",
        "Dynamic Category Management (Add/Delete).",
        "HTMX integration for asynchronous, partial UI updates without full page reloads, providing an SPA-like experience."
    ]
    for feature in features:
        story.append(Paragraph(f"• {feature}", normal_style))
    story.append(Spacer(1, 12))

    # Tech Stack
    story.append(Paragraph("3. Technology Stack", heading_style))
    tech_stack = [
        "Backend: Python, Django (Web Framework)",
        "Frontend: HTML, Tailwind CSS, HTMX",
        "Database: SQLite (Default Django Database)",
        "Data Visualization: Plotly",
        "Data Handling: django-import-export, python-dateutil"
    ]
    for tech in tech_stack:
        story.append(Paragraph(f"• {tech}", normal_style))
    story.append(Spacer(1, 20))

    # Viva Questions
    story.append(Paragraph("4. Expected Viva Questions & Answers", heading_style))
    
    qas = [
        ("Q1: What framework is used for the backend and why?", 
         "A: Django, a high-level Python web framework. It was chosen for its rapid development capabilities, built-in admin panel, ORM, and robust security features like CSRF and SQL injection protection."),
        
        ("Q2: How does the application handle dynamic updates without reloading the page?", 
         "A: By using HTMX. Instead of writing complex JavaScript architectures (like React or Vue), HTMX allows sending AJAX requests directly from HTML attributes and swaps specific parts of the DOM with the HTML fragments returned by Django views."),
        
        ("Q3: How are the charts generated?", 
         "A: The application uses Plotly. Django views process the transaction data using the ORM (grouping by category or calculating sums), and Plotly generates interactive HTML/JS chart components which are injected into the template."),
        
        ("Q4: How did you implement CSV Import and Export?", 
         "A: By integrating the 'django-import-export' library. A custom 'TransactionResource' class is defined to explicitly map columns (date, type, category, amount) and handle data validation during the transfer."),
        
        ("Q5: What happens if a user uploads a CSV with different date formats like MM/DD/YYYY vs YYYY-MM-DD?", 
         "A: A CustomDateWidget was implemented using the 'dateutil.parser' library. This robustly interprets various date string formats and standardizes them for the database, preventing common import parsing errors."),
        
        ("Q6: How are expenses and incomes differentiated in the database?", 
         "A: The Transaction model has a choice field named 'type' that accepts either 'income' or 'expense'. Django's ORM uses this field to filter and aggregate totals (e.g., using SUM and Q objects)."),
        
        ("Q7: How is the database structured?", 
         "A: The core models are User (extending Django's AbstractUser), Category (linked to User), and Transaction (linked to User and Category with a many-to-one relationship). Constraints are used to prevent duplicate categories for a single user."),
        
        ("Q8: What is the purpose of Tailwind CSS in this project?", 
         "A: Tailwind is a utility-first CSS framework. It allows for rapid UI development by applying pre-existing utility classes directly in the HTML, resulting in a modern, responsive, and consistent design without writing custom CSS files.")
    ]

    for q, a in qas:
        story.append(Paragraph(q, question_style))
        story.append(Paragraph(a, answer_style))

    doc.build(story)
    print(f"PDF generated successfully at: {os.path.abspath('Project_Report_and_Viva_Questions.pdf')}")

if __name__ == '__main__':
    generate_pdf()
