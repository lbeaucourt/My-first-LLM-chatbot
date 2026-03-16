from src.crew import MyCrew
import os 

os.environ["OTEL_SDK_DISABLED"] = "true"

def main():
    my_crew = MyCrew()
    while True:
        user_input = input("User: ")

        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        response_content = my_crew.crew().kickoff(
                    inputs={
                        "user_input": user_input 
                })
        if response_content:
            print("Assistant: " + response_content.raw)

if __name__ == "__main__":
    main()
