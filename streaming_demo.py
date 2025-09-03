import requests
import json
import time

def stream_response(prompt: str, model: str = "openai/gpt-4.1-nano"):
    """
    Stream a response from OpenRouter API with real-time output.

    Args:
        prompt (str): The user's question/prompt
        model (str): The model to use for generation
    """
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": "Bearer sk-or-v1-<redacted>",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": True
    }

    print(f"🤖 Streaming response from {model}...")
    print("=" * 50)

    buffer = ""
    try:
        with requests.post(url, headers=headers, json=payload, stream=True) as response:
            if response.status_code != 200:
                print(f"❌ Error: {response.status_code}")
                print(f"Response: {response.text}")
                return

            for chunk in response.iter_content(chunk_size=1024, decode_unicode=True):
                if chunk:
                    buffer += chunk

                    # Process complete lines from the buffer
                    while True:
                        line_end = buffer.find('\n')
                        if line_end == -1:
                            break

                        line = buffer[:line_end].strip()
                        buffer = buffer[line_end + 1:]

                        # Handle SSE data lines
                        if line.startswith('data: '):
                            data = line[6:]

                            # Check for stream completion
                            if data == '[DONE]':
                                print("\n" + "=" * 50)
                                print("✅ Stream completed!")
                                return

                            # Parse and display content
                            try:
                                data_obj = json.loads(data)
                                content = data_obj["choices"][0]["delta"].get("content")
                                if content:
                                    print(content, end="", flush=True)
                            except json.JSONDecodeError:
                                # Handle non-JSON payloads (like comments)
                                pass
                        # Handle OpenRouter processing comments
                        elif line.startswith(': OPENROUTER PROCESSING'):
                            print("⏳ Processing... ", end="", flush=True)
                        elif line.startswith(':'):
                            # Ignore other SSE comments
                            pass

    except Exception as e:
        print(f"\n❌ Error during streaming: {e}")
        print(f"Buffer content: {buffer}")

def stream_with_cancellation_demo():
    """
    Demonstrate streaming with cancellation capability.
    """
    print("🚀 Streaming with Cancellation Demo")
    print("=" * 50)

    # Simulate a long prompt that might take time to process
    long_prompt = "Write a detailed story about a space explorer discovering a new planet. Make it at least 500 words with vivid descriptions."

    print("Starting stream... (this will run for a few seconds)")
    print("Note: In a real application, you could cancel this stream")

    # Start the stream
    start_time = time.time()
    stream_response(long_prompt)
    end_time = time.time()

    print(f"\n⏱  Total time: {end_time - start_time:.2f} seconds")

def simple_stream_demo():
    """
    Simple streaming demo with a short prompt.
    """
    print("🎯 Simple Streaming Demo")
    print("=" * 50)

    prompt = "Explain quantum computing in simple terms in 3 sentences."
    stream_response(prompt)

if __name__ == '__main__':
    print("OpenRouter Streaming API Demo")
    print("=" * 50)
    print()

    # Run simple demo first
    simple_stream_demo()
    print("\n" + "=" * 50)
    print()

    # Run cancellation demo
    stream_with_cancellation_demo()
