from openai import OpenAI
import json

# Initialize client - set your API key as environment variable
# export OPENAI_API_KEY="your-actual-api-key"
client = OpenAI()  # Will use OPENAI_API_KEY environment variable

# Prompt with schema enforcement
prompt = """
Extract structured information from the text and return JSON only.

Text: "John ordered 2 laptops for delivery to New York on September 20, 2025."

Schema:
{
  "customer_name": string,
  "product": string,
  "quantity": number,
  "delivery_city": string,
  "delivery_date": string (YYYY-MM-DD)
}
"""

# Call GPT model with error handling
try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    
    # Get model output
    raw_output = response.choices[0].message.content.strip()
    print("Raw Output:\n", raw_output)
    
    # Parse as JSON (if valid)
    try:
        data = json.loads(raw_output)
        print("\nParsed JSON:\n", json.dumps(data, indent=2))
    except json.JSONDecodeError:
        print("\n⚠️ The model did not return valid JSON.")
        
except Exception as e:
    print(f"\n❌ API Error: {e}")
    print("\n💡 Solutions:")
    print("   • Check your OpenAI billing at https://platform.openai.com/usage")
    print("   • Add payment method or purchase credits")
    print("   • Wait if you hit rate limits")