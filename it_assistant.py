import ollama

# Match your specific 9B model or use a lighter one for speed
MODEL_NAME = 'qwen2.5:1.5b' 

def help_desk_chat():
    print(f"--- Help Desk AI ({MODEL_NAME}) is online. Type 'exit' to quit. ---")
    
    while True:
        user_input = input("\nSupport Question: ")
        if user_input.lower() == 'exit':
            break
            
        print("\n--- AI is thinking... ---\n")
        
        # System prompt sets the persona for better results
        response = ollama.chat(model=MODEL_NAME, messages=[
            {'role': 'system', 'content': 'You are a Tier 1 Help Desk Technician. Provide concise, step-by-step troubleshooting advice.'},
            {'role': 'user', 'content': user_input}
        ], stream=True)
        
        for chunk in response:
            print(chunk['message']['content'], end='', flush=True)
        print()

if __name__ == "__main__":
    help_desk_chat()