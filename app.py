# CV Generator - Main Application
import json
import sys
from pathlib import Path

from generator.models import load_cv_from_json
from generator.html_renderer import render_cv
from generator.pdf_generator import create_pdf


def main():
    """Main entry point for CV generation"""
    
    try:
        # Load JSON data
        print("📄 Loading CV data...")
        with open("data/saqib.json") as f:
            raw_data = json.load(f)
        
        # Validate and parse data
        print("✓ Validating CV data...")
        cv_data = load_cv_from_json(raw_data)
        
        # Convert to dictionary for template rendering
        data_dict = cv_data.to_dict()
        
        # Render HTML
        print("🎨 Rendering HTML template...")
        html = render_cv(data_dict)
        
        # Generate PDF
        print("📑 Generating PDF...")
        success = create_pdf(html)
        
        if success:
            print("\n" + "="*50)
            print("✓ CV Generation Successful!")
            print("="*50)
            print("Output: output/generated_cv.pdf")
            return 0
        else:
            print("\n⚠️  PDF generation completed with warnings")
            return 1
            
    except FileNotFoundError as e:
        print(f"✗ File not found: {e}")
        print("Make sure data/saqib.json exists")
        return 1
    except json.JSONDecodeError as e:
        print(f"✗ Invalid JSON format: {e}")
        return 1
    except KeyError as e:
        print(f"✗ Missing required field in JSON: {e}")
        return 1
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())



