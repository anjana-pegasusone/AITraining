# Import necessary libraries for Flask web framework and AI integration
from flask import Flask, url_for, render_template, request, jsonify
import google.generativeai as genai  # Google's Gemini AI API
import json  # For parsing JSON responses

# CSS HELPER FUNCTIONS
def load_static_css(filename):
    """Generate URL path for CSS files in the static directory"""
    return url_for('static', filename=f'css/{filename}')

def inject_css():
    """Make CSS loading function available to all templates"""
    return dict(css=load_static_css)

def init_css(app):
    """Set up CSS configuration for the Flask application"""
    app.context_processor(inject_css)  # Register CSS function for templates
    app.static_folder = 'static'       # Define static files directory
    app.static_url_path = '/static'    # Define URL path for static files

# AI API CONFIGURATION
# Configure Google Gemini AI with API key for text processing
genai.configure(api_key="AIzaSyDcNaliBXRU1Mi5yacZ00ngZnjpfVLlOAM")

# FLASK APPLICATION SETUP
# Create Flask application instance and initialize CSS support
app = Flask(__name__)
init_css(app)

# ROUTE: Home page
@app.route('/')
def extractor():
    """Display the main extraction form page"""
    return render_template('extractor.html')  # Render the HTML form

# ROUTE: Process text extraction request
@app.route('/extract', methods=['POST'])
def extract_fields():
    """Extract structured data from user input using AI"""
    try:
        # GET USER INPUT from the form
        input_text = request.form.get('input_text', '').strip()
        
        # VALIDATE INPUT - check if text was provided
        if not input_text:
            return jsonify({'error': 'Please enter text to extract'})
        
        # CREATE AI PROMPT with structured schema for extraction
        prompt = f"""
Extract structured information from this order request and return JSON only.

Sentence: {input_text}

Schema:
{{
  "customer_code": "string",
  "customer_name": "string",
  "gps_location": {{
    "latitude": "number",
    "longitude": "number"
  }},
  "zone": "string",
  "address": {{
    "building_number": "string",
    "flat_number": "string",
    "street_number": "string"
  }},
  "request": {{
    "water_delivery": "number",
    "coupon_delivery": "number",
    "offers_requested": "boolean",
    "description": "string"
  }}
}}
"""
        
        # CALL AI MODEL to process the text
        model = genai.GenerativeModel("gemini-1.5-flash")  # Initialize Gemini model
        response = model.generate_content(prompt)          # Send prompt to AI
        
        # GET RAW RESPONSE from AI
        raw_output = response.text.strip()
        
        # CLEAN JSON RESPONSE - remove markdown formatting if present
        json_text = raw_output
        if "```json" in raw_output:  # Check for JSON code block
            json_text = raw_output.split("```json")[1].split("```")[0].strip()
        elif "```" in raw_output:    # Check for generic code block
            json_text = raw_output.split("```")[1].strip()
        
        # PARSE JSON and return successful response
        data = json.loads(json_text)  # Convert JSON string to Python dict
        return jsonify({'success': True, 'data': data})
        
    # HANDLE ERRORS
    except json.JSONDecodeError:
        # JSON parsing failed
        return jsonify({'error': 'Failed to parse response from AI. Please try again.'})
    except Exception as e:
        # Any other error (API issues, network problems, etc.)
        return jsonify({'error': f'API Error: {str(e)}'})

# APPLICATION STARTUP
if __name__ == '__main__':
    # Run the Flask development server with debug mode enabled
    app.run(debug=True)  # Debug=True enables auto-reload and error details