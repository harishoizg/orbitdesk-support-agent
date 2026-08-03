from graph import support_agent
import json


response = support_agent(question)
    return response



if __name__ == "__main__":

    question = input(
        "Ask OrbitDesk Support: "
    )

    result = run_agent(question)

    print("\nFinal Response:")
    print(
        json.dumps(
            result,
            indent=4
        )
    )