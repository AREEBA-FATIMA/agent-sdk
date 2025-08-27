from agents import Runner
from config import config
from triage import triage_agent

def main():
    prompt = input("Enter your question: ")
    result = Runner.run_sync(triage_agent, prompt, run_config=config)
    print(result.final_output)

if __name__ == "__main__":
    main()

