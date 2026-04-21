import argparse
import sys
import json
from src.agent import AIAgent
from src.exceptions import AgentInputError, AgentProcessingError

def main():
    parser = argparse.ArgumentParser(description="Run the AI Agent CLI.")
    parser.add_argument("--input", type=str, required=True, help="Text input for the AI agent to process.")
    
    args = parser.parse_args()
    
    agent = AIAgent(name="CLI-Agent")
    
    try:
        result = agent.process(args.input)
        print("\n--- Agent Output ---")
        print(json.dumps(result, indent=2))
        print("--------------------\n")
    except AgentInputError as e:
        print(f"\n[Error] Invalid Input: {e}\n", file=sys.stderr)
        sys.exit(1)
    except AgentProcessingError as e:
        print(f"\n[Error] Processing Failed: {e}\n", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n[Error] Unexpected Failure: {e}\n", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
