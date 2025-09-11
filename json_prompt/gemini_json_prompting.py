import google.generativeai as genai
import json
import os

# Set your Gemini API Key
genai.configure(api_key="AIzaSyDcNaliBXRU1Mi5yacZ00ngZnjpfVLlOAM")

# Define prompt
prompt = """
Extract structured information from this order request and return JSON only.

Sentence: The customer code for customer Maria Lopez is CUST1234. Her GPS location has a latitude of 25.276987 and a longitude of 55.296249. She belongs to Zone A, and her address is Building 12, Flat 304, Street 45. Her request includes 5 water bottles for water delivery, 1 coupon book for coupon delivery, and she has requested offers, with the description: “Customer requested delivery of 5 water bottles and 1 coupon book.”


Schema:
{
  "customer_code": “string",
  “customer_name": "string",
  "gps_location": {
    "latitude": "number",
    "longitude": "number"
  },
  "zone": "string",
  "address": {
    "building_number": "string",
    "flat_number": "string",
    "street_number": "string"
  },
  "request": {
    "water_delivery": "number",
    "coupon_delivery": "number",
    "offers_requested": "boolean",
    "description": "string"
  }
}
"""

# Call Gemini model
try:
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)

    raw_output = response.text.strip()
    print("Raw Output:\n", raw_output)

    # Extract JSON from markdown code blocks if present
    json_text = raw_output
    if "```json" in raw_output:
        json_text = raw_output.split("```json")[1].split("```")[0].strip()
    elif "```" in raw_output:
        json_text = raw_output.split("```")[1].strip()

    # Try parsing JSON
    try:
        data = json.loads(json_text)
        print("\nParsed JSON:\n", json.dumps(data, indent=2))
    except json.JSONDecodeError:
        print("\n⚠️ Gemini did not return valid JSON.")

except Exception as e:
    print(f"\n❌ API Error: {e}")
