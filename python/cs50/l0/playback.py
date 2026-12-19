def main():
    prompt = input("")
    slower_text = prompt.replace(" ", "...")
    up_prompt = slower_text.strip()
    print(up_prompt)

main()