from xhtml2pdf import pisa
import os


def create_pdf(html_content: str, output_path: str = "output/generated_cv.pdf") -> bool:
    """
    Convert HTML content to PDF file with professional styling.
    
    Args:
        html_content: HTML string to convert to PDF
        output_path: Path where PDF should be saved
        
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    
    # Wrap with professional styles optimized for xhtml2pdf
    enhanced_html = wrap_with_professional_styles(html_content)
    
    try:
        with open(output_path, "w+b") as pdf_file:
            pisa_status = pisa.pisaDocument(enhanced_html, pdf_file)
            
            if pisa_status.err:
                print(f"Warning: PDF generation completed with warnings")
                
        print(f"✓ PDF Created successfully: {output_path}")
        return True
        
    except Exception as e:
        print(f"✗ Error creating PDF: {e}")
        raise


def wrap_with_professional_styles(html_content: str) -> str:
    """
    Wrap HTML with professional xhtml2pdf-compatible styles.
    Ensures proper formatting, alignment, and visual hierarchy.
    """
    
    styles = """
    <style type="text/css">
        @page {
            size: A4;
            margin-top: 0.5in;
            margin-bottom: 0.5in;
            margin-left: 0.6in;
            margin-right: 0.6in;
        }
        
        * {
            margin: 0;
            padding: 0;
            font-family: Arial, Helvetica, sans-serif;
        }
        
        body {
            font-family: Arial, Helvetica, sans-serif;
            font-size: 11pt;
            line-height: 1.35;
            color: #000;
            background: #fff;
        }
        
        /* HEADER */
        .header {
            text-align: center;
            margin-bottom: 10pt;
            padding-bottom: 6pt;
            border-bottom: 2pt solid #000;
            page-break-after: avoid;
        }
        
        .name {
            font-size: 26pt;
            font-weight: bold;
            margin-bottom: 2pt;
        }
        
        .headline {
            font-size: 12pt;
            margin-bottom: 4pt;
        }
        
        .contact-info {
            font-size: 10pt;
            line-height: 1.2;
        }
        
        .contact-info a {
            color: #0563c1;
            text-decoration: none;
        }
        
        /* SECTIONS */
        .section {
            margin-bottom: 10pt;
            page-break-inside: avoid;
        }
        
        .section-heading {
            font-size: 12pt;
            font-weight: bold;
            margin-top: 10pt;
            margin-bottom: 6pt;
            padding-bottom: 2pt;
            border-bottom: 1.5pt solid #000;
            text-transform: uppercase;
            letter-spacing: 1pt;
            page-break-after: avoid;
        }
        
        /* SUMMARY */
        .summary-text {
            font-size: 11pt;
            line-height: 1.35;
            margin-bottom: 0;
        }
        
        /* SKILLS */
        .skills-container {
            font-size: 10.5pt;
            line-height: 1.3;
        }
        
        .skill-category {
            display: block;
            margin-bottom: 1pt;
        }
        
        .skill-category-name {
            font-weight: bold;
        }
        
        /* ENTRIES */
        .entry {
            margin-bottom: 8pt;
            page-break-inside: avoid;
        }
        
        .entry-header {
            margin-bottom: 1pt;
        }
        
        .entry-title {
            font-size: 11pt;
            font-weight: bold;
            display: inline;
        }
        
        .entry-dates {
            font-size: 10pt;
            float: right;
            text-align: right;
        }
        
        .entry-subtitle {
            font-size: 10.5pt;
            font-weight: 600;
            margin-bottom: 3pt;
            margin-top: 0;
            clear: both;
        }
        
        .entry-detail {
            font-size: 10pt;
            margin-bottom: 2pt;
            margin-top: 1pt;
        }
        
        .entry-tech {
            font-size: 10pt;
            margin-bottom: 3pt;
            margin-top: 2pt;
        }
        
        .entry-list {
            margin-left: 14pt;
            font-size: 10pt;
            line-height: 1.3;
            list-style-type: disc;
            margin-top: 2pt;
            margin-bottom: 0;
        }
        
        .entry-list li {
            margin-bottom: 2pt;
        }
        
        .entry-links {
            font-size: 10pt;
            margin-top: 3pt;
            margin-left: 14pt;
        }
        
        .entry-links a {
            color: #0563c1;
            text-decoration: none;
        }
        
        /* CERTIFICATIONS */
        .cert-entry {
            margin-bottom: 4pt;
            page-break-inside: avoid;
        }
        
        .cert-title {
            font-size: 10.5pt;
            font-weight: bold;
            margin-bottom: 1pt;
            margin-top: 0;
        }
        
        .cert-issuer {
            font-size: 10pt;
            margin: 0;
        }
        
        /* AWARDS */
        .award-entry {
            margin-bottom: 6pt;
            page-break-inside: avoid;
        }
        
        .award-title {
            font-size: 10.5pt;
            font-weight: bold;
            margin-bottom: 2pt;
            margin-top: 0;
        }
        
        .award-year {
            font-weight: normal;
            color: #666;
        }
        
        .award-description {
            font-size: 10pt;
            line-height: 1.3;
            margin: 0;
        }
        
        /* LISTS */
        ul {
            list-style-type: disc;
        }
        
        li {
            color: #000;
        }
        
        /* HEADINGS */
        h1, h2, h3 {
            font-weight: bold;
            margin: 0;
        }
        
        /* LINKS */
        a {
            color: #0563c1;
            text-decoration: none;
        }
    </style>
    """
    
    # Insert styles into HTML
    if '<head>' in html_content:
        html_content = html_content.replace('<head>', '<head>' + styles)
    else:
        html_content = '<!DOCTYPE html><html><head>' + styles + '</head><body>' + html_content + '</body></html>'
    
    return html_content