from groq1 import gen_response


def prompt_lab():
    print("=== Prompt Experiment Lab ===")
    print("Let's see how the AI reacts to different styles of prompts.\n")

    
    vague_prompt = input("Type a simple or unclear/vague prompt: ")
    print("\nResult for unclear/vague prompt:")
    print(gen_response(vague_prompt))

    
    clear_prompt = input("\nType a detailed/specific prompt: ")
    print("\nResult for detailed prompt:")
    print(gen_response(clear_prompt))

    
    context_prompt = input("\nType a prompt with extra context: ")
    print("\nResult for contextual prompt:")
    print(gen_response(context_prompt))

    
    print("\n _------REFLECTIOn----------")
    print("1. What differences did you notice in the answers?")
    print("2. Did more detail improve the output?")
    print("3. Which style gave the best response?")


if __name__ == "__main__":
    prompt_lab()