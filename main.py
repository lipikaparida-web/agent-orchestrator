from agent import run_agent
from utils import retry
import json


def main():
    print("🤖 AI Agent Started (type 'exit' to quit)\n")

    while True:
        try:
            user_input = input("Enter your query: ").strip()

            if not user_input:
                print("⚠️ Please enter something.\n")
                continue

            if user_input.lower() == "exit":
                print("👋 Exiting... Goodbye!")
                break

            # Run agent with retry
            result = retry(lambda: run_agent(user_input))

            # Pretty output
            print("\nFinal Output:")
            print(json.dumps(result, indent=2))
            print()

        except KeyboardInterrupt:
            print("\n👋 Interrupted. Exiting...")
            break

        except Exception as e:
            print(f"\n❌ Unexpected Error: {e}\n")


if __name__ == "__main__":
    main()