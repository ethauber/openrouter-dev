import requests
import json

# "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
# "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
# "model": "openai/gpt-4o", # Optional. It is actually required

if __name__ == '__main__':
  response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
      "Authorization": "Bearer sk-or-v1-<redacted>",
      "Content-Type": "application/json"
    },
    data=json.dumps({
      "model": "openai/gpt-4o",
      "messages": [
        {
          "role": "user",
          "content": "What is the meaning of life?"
        }
      ]
    })
  )
  
  print('Response Status:', response.status_code)
  
  if response.status_code == 200:
    try:
      response_data = response.json()
      print('\nFull Response:')
      print(json.dumps(response_data, indent=2))
      
      # Extract and print the AI's response content
      if 'choices' in response_data and len(response_data['choices']) > 0:
        ai_message = response_data['choices'][0]['message']
        print(f'\nAI Response: {ai_message["content"]}')
      else:
        print('\nNo response content found in the response')
        
    except json.JSONDecodeError as e:
      print(f'Error parsing JSON response: {e}')
      print('Raw response:', response.text)
  else:
    print(f'Error: {response.status_code}')
    print('Response text:', response.text)
