import asyncio
import sys
import os
import json

# Add the project root to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from utu.agents import SimpleAgent

async def process_message(message):
    """Process a single message through the Student Agent"""
    try:
        async with SimpleAgent(config="simple_agents/student_agent.yaml") as agent:
            response = await agent.chat(message)
            # Extract the final output string from the RunResult object
            if hasattr(response, 'final_output'):
                return response.final_output
            return str(response)
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    """Main function for API usage - reads from stdin and writes to stdout"""
    # Set UTF-8 encoding for proper Unicode handling
    sys.stdout.reconfigure(encoding='utf-8')
    
    try:
        # Read message from stdin
        message = sys.stdin.read().strip()  # Changed to read all input
        
        if not message:
            print(json.dumps({"error": "No message provided"}, ensure_ascii=False))
            return
        
        # Process the message
        result = asyncio.run(process_message(message))
        
        # Output the result as JSON
        print(json.dumps({"response": result}, ensure_ascii=False))

    except Exception as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
