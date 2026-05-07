import ollama as ol
import pandas as pd
import threading
import time
import os
from colorama import Fore as color


# create conversation memory
conversation = [
    {
        "role": "system",
        "content": "You are a helpful assistant. You can answer in Swedish."
    }
]

def read_file(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            return file.read()
    else:
        return "File not found."

# load CSV once
#df = pd.read_csv("data.csv")

thinking = False

while True:

    # get user input
    user_input = input(color.CYAN + "\nYou: ")

    # exit condition
    if user_input.lower() == "exit":
        print(color.RED + "Exiting the program.")
        break

    if user_input.startswith("read "):
        file_path = user_input.replace("read ", "").strip()

        try:
            file_content = read_file(file_path)

            print("\n--- FILE CONTENT ---")
            print(file_content[:2000])  # begränsa output
            print("--------------------")
        except Exception as e:
            print(f"Error reading file: {e}")
        continue

    # add user message
    conversation.append({
        "role": "user",
        "content": user_input
    })

    thinking = True
    animation = threading.Thread(target=lambda: print(color.YELLOW + "Thinking...", end="", flush=True) or [time.sleep(0.5) for _ in range(10)])
    animation.start()

    # get AI response
    response = ol.chat(
        model="gemma",
        messages=conversation[-40:]
    )

    thinking = False
    animation.join()
    # extract assistant message
    assistant_message = response["message"]

    # save assistant message to memory
    conversation.append(assistant_message)
    
    # print response
    print("\r" + " " * 50, end="")  # clear line
    print(color.GREEN + "\nAssistant:")
    print(assistant_message["content"])

    # optional: show dataframe preview
    #print("\nData preview:")
    #print(df.head())