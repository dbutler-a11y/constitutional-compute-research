#!/usr/bin/env python3
"""
Convert research files (MD and PY) to PDF for easy viewing
"""

import os
import sys
import glob
from pathlib import Path
import markdown
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.colors import black, blue, green, red
from pygments import highlight
from pygments.lexers import PythonLexer, get_lexer_by_name
from pygments.formatters import get_formatter_by_name
import re

def create_pdfs_folder():
    """Create a PDFs folder if it doesn't exist"""
    pdf_folder = Path("pdfs")
    pdf_folder.mkdir(exist_ok=True)
    return pdf_folder

def convert_markdown_to_pdf(md_file_path, pdf_folder):
    """Convert a Markdown file to PDF"""
    try:
        # Read markdown file
        with open(md_file_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown.markdown(md_content, extensions=['extra', 'codehilite'])
        
        # Create PDF
        pdf_filename = pdf_folder / f"{Path(md_file_path).stem}.pdf"
        doc = SimpleDocTemplate(str(pdf_filename), pagesize=A4,
                              rightMargin=inch, leftMargin=inch,
                              topMargin=inch, bottomMargin=inch)
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            textColor=blue,
            spaceAfter=12,
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=black,
            spaceAfter=8,
        )
        
        normal_style = styles['Normal']
        
        # Parse HTML and create PDF elements
        elements = []
        
        # Add title
        elements.append(Paragraph(f"📄 {Path(md_file_path).name}", title_style))
        elements.append(Spacer(1, 12))
        
        # Simple HTML to PDF conversion
        lines = html_content.split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                elements.append(Spacer(1, 6))
                continue
                
            # Handle headers
            if line.startswith('<h1>') and line.endswith('</h1>'):
                text = re.sub('<.*?>', '', line)
                elements.append(Paragraph(text, title_style))
            elif line.startswith('<h2>') and line.endswith('</h2>'):
                text = re.sub('<.*?>', '', line)
                elements.append(Paragraph(text, heading_style))
            elif line.startswith('<h3>') and line.endswith('</h3>'):
                text = re.sub('<.*?>', '', line)
                elements.append(Paragraph(text, heading_style))
            # Handle code blocks
            elif '<code>' in line:
                text = re.sub('<.*?>', '', line)
                elements.append(Preformatted(text, styles['Code']))
            # Handle paragraphs
            elif line.startswith('<p>') and line.endswith('</p>'):
                text = re.sub('<.*?>', '', line)
                if text:
                    elements.append(Paragraph(text, normal_style))
            # Handle lists
            elif line.startswith('<li>') and line.endswith('</li>'):
                text = re.sub('<.*?>', '', line)
                elements.append(Paragraph(f"• {text}", normal_style))
            # Handle other content
            else:
                cleaned_line = re.sub('<.*?>', '', line)
                if cleaned_line:
                    elements.append(Paragraph(cleaned_line, normal_style))
        
        # Build PDF
        doc.build(elements)
        print(f"✅ Created: {pdf_filename}")
        return True
        
    except Exception as e:
        print(f"❌ Error converting {md_file_path}: {e}")
        return False

def convert_python_to_pdf(py_file_path, pdf_folder):
    """Convert a Python file to PDF with syntax highlighting"""
    try:
        # Read Python file
        with open(py_file_path, 'r', encoding='utf-8') as f:
            py_content = f.read()
        
        # Create PDF
        pdf_filename = pdf_folder / f"{Path(py_file_path).stem}.pdf"
        doc = SimpleDocTemplate(str(pdf_filename), pagesize=A4,
                              rightMargin=0.5*inch, leftMargin=0.5*inch,
                              topMargin=inch, bottomMargin=inch)
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'PythonTitle',
            parent=styles['Heading1'],
            fontSize=16,
            textColor=green,
            spaceAfter=12,
        )
        
        code_style = ParagraphStyle(
            'PythonCode',
            parent=styles['Code'],
            fontSize=8,
            fontName='Courier',
            leftIndent=0,
            rightIndent=0,
        )
        
        elements = []
        
        # Add title
        elements.append(Paragraph(f"🐍 {Path(py_file_path).name}", title_style))
        elements.append(Spacer(1, 12))
        
        # Add file path info
        elements.append(Paragraph(f"<b>File:</b> {py_file_path}", styles['Normal']))
        elements.append(Spacer(1, 12))
        
        # Split content into manageable chunks to avoid ReportLab issues
        lines = py_content.split('\n')
        current_chunk = []
        
        for line in lines:
            # Escape HTML characters
            line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            current_chunk.append(line)
            
            # Add chunk when it gets too big (every 50 lines)
            if len(current_chunk) >= 50:
                chunk_text = '\n'.join(current_chunk)
                elements.append(Preformatted(chunk_text, code_style))
                elements.append(Spacer(1, 6))
                current_chunk = []
        
        # Add remaining lines
        if current_chunk:
            chunk_text = '\n'.join(current_chunk)
            elements.append(Preformatted(chunk_text, code_style))
        
        # Build PDF
        doc.build(elements)
        print(f"✅ Created: {pdf_filename}")
        return True
        
    except Exception as e:
        print(f"❌ Error converting {py_file_path}: {e}")
        return False

def main():
    """Main function to convert all MD and PY files to PDF"""
    print("🔄 Converting research files to PDF...")
    
    # Create PDFs folder
    pdf_folder = create_pdfs_folder()
    
    # Find all MD files
    md_files = glob.glob('**/*.md', recursive=True)
    py_files = glob.glob('**/*.py', recursive=True)
    
    # Filter out files in unwanted directories
    excluded_dirs = {'node_modules', '.next', '__pycache__', '.git', 'venv', 'env', 'pdfs'}
    
    md_files = [f for f in md_files if not any(excluded in f for excluded in excluded_dirs)]
    py_files = [f for f in py_files if not any(excluded in f for excluded in excluded_dirs)]
    
    print(f"📝 Found {len(md_files)} Markdown files")
    print(f"🐍 Found {len(py_files)} Python files")
    print()
    
    # Convert MD files
    md_success = 0
    for md_file in md_files:
        print(f"Converting: {md_file}")
        if convert_markdown_to_pdf(md_file, pdf_folder):
            md_success += 1
    
    print()
    
    # Convert PY files
    py_success = 0
    for py_file in py_files:
        print(f"Converting: {py_file}")
        if convert_python_to_pdf(py_file, pdf_folder):
            py_success += 1
    
    print()
    print(f"✅ Conversion complete!")
    print(f"📝 Markdown files converted: {md_success}/{len(md_files)}")
    print(f"🐍 Python files converted: {py_success}/{len(py_files)}")
    print(f"📁 PDFs saved in: {pdf_folder.absolute()}")

if __name__ == "__main__":
    main()