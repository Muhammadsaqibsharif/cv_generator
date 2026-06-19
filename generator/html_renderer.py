# HTML rendering logic using Jinja2 templates
from jinja2 import Environment, FileSystemLoader, select_autoescape
from typing import Dict, Any


def render_cv(data: Dict[str, Any], template_name: str = "professional.html") -> str:
    """
    Render CV data to HTML using Jinja2 template.
    
    Args:
        data: Dictionary containing CV data (can be raw dict or CVData.to_dict())
        template_name: Name of the template file to use (default: professional.html)
        
    Returns:
        str: Rendered HTML content
    """
    
    # Initialize Jinja2 environment
    env = Environment(
        loader=FileSystemLoader("templates"),
        autoescape=select_autoescape(['html', 'xml']),
        trim_blocks=True,
        lstrip_blocks=True
    )
    
    # Load template
    template = env.get_template(template_name)
    
    # Render template with data
    html_content = template.render(**data)
    
    return html_content