from typing import List, Optional
import argparse

def generate_template(topic: str) -> List[str]:
    """
    Generate a 35-prompt template for a specific topic.

    Parameters:
    - topic: The subject for generating questions.

    Returns:
    - A list of 35 questions related to the topic.
    """
    template = [
        f"1. What is {topic}?",
        f"2. Could you please explain {topic} in depth?",
        f"3. Are there any other terms for {topic}?",
        f"4. Why is it known as {topic}?",
        f"5. What is the history of {topic}?",
        f"6. Could you please provide a timeline of the history of {topic}?",
        f"7. Where did {topic} occur?",
        f"8. Why did {topic} occur?",
        f"9. How did {topic} occur?",
        f"10. When did {topic} occur?",
        f"11. When did {topic} begin?",
        f"12. When did {topic} end?",
        f"13. What was the duration of {topic}?",
        f"14. Could you please provide a timeline of {topic}?",
        f"15. What occurred before {topic}?",
        f"16. What occurred during {topic}?",
        f"17. What occurred after {topic}?",
        f"18. What were the causes of {topic}?",
        f"19. What were the main events of {topic}?",
        f"20. What were the effects of {topic}?",
        f"21. What forms our understanding of {topic}?",
        f"22. What are the main concepts of {topic}?",
        f"23. What are the main theories of {topic}?",
        f"24. When was {topic} proposed?",
        f"25. Who proposed {topic}?",
        f"26. When was {topic} named?",
        f"27. What developments contributed to the naming of {topic}?",
        f"28. What is the history of the concept of {topic}?",
        f"29. Could you please provide a timeline of the history of the concept of {topic}?",
        f"30. What is the historiography of {topic}?",
        f"31. Could you please provide a timeline of the historiography of {topic}?",
        f"32. What is the significance of {topic}?",
        f"33. What is the importance of {topic}?",
        f"34. Could you please provide a detailed alphanumeric outline of the topics of this conversation?",
        "35. [TIMESTAMP]"
    ]
    return template

def generate_metadata(topic: str, conversation_title: Optional[str] = None, ai: str = "ChatGPT (GPT-5)", developer: str = "OpenAI", user: Optional[str] = None) -> str:
    """
    Generate metadata for the conversation, including conversation title, AI, developer, and user name if provided.

    Parameters:
    - topic: The subject of the conversation.
    - conversation_title: Optional custom title for the conversation.
    - ai: The AI used (default is ChatGPT (GPT-5)).
    - developer: The organization behind the AI model (default is OpenAI).
    - user: Optional user name.

    Returns:
    - Formatted metadata string for the conversation.
    """
    conversation_title = conversation_title or topic
    metadata = f"""
[{conversation_title.upper()}]

AI-GENERATED TITLE: \"(ENTER AI-GENERATED CONVERSATION TITLE HERE)\"

ASSISTANT: {ai}

DEVELOPER: {developer}

"""
    if user:
        metadata += f"USER: {user}\n"
    else:
        metadata += "USER: John Blattner\n"

    metadata += "\nTIMESTAMP: (ENTER TIMESTAMP HERE)\n"
    return metadata

def main():
    """
    Main function to prompt the user for input, generate the template and metadata, and display them.
    """
    parser = argparse.ArgumentParser(description="Generate a 35-prompt template and metadata for a given topic.")
    parser.add_argument("--topic", type=str, help="The topic for generating questions.")
    parser.add_argument("--conversation_title", type=str, help="Custom title for the conversation (defaults to the topic).")
    parser.add_argument("--ai_name", type=str, default="ChatGPT (GPT-5)", help="The AI chatbot name (default is 'ChatGPT (GPT-5)').")
    parser.add_argument("--developer_name", type=str, default="OpenAI", help="The developer name (default is 'OpenAI').")
    parser.add_argument("--user_name", type=str, default="John Blattner", help="The user name (default is 'John Blattner').")

    args = parser.parse_args()

    if not args.topic:
        topic = input("Enter the topic that you want to explore in detail (e.g., 'the Big Bang'): ").strip()
        while not topic:
            print("Topic cannot be empty. Please enter a valid topic.")
            topic = input("Enter the topic that you want to explore in detail (e.g., 'the Big Bang'): ").strip()

        conversation_title = input("Enter a custom title for the conversation (or leave blank to use the topic as the title): ").strip() or topic
        ai_name = input("Enter the AI chatbot name (or leave blank for default 'ChatGPT (GPT-5)'): ").strip() or "ChatGPT (GPT-5)"
        developer_name = input("Enter the developer name (or leave blank for default 'OpenAI'): ").strip() or "OpenAI"
        user_name = input("Enter your name (or leave blank for default 'John Blattner'): ").strip() or "John Blattner"
    else:
        topic = args.topic.strip()
        conversation_title = args.conversation_title.strip() if args.conversation_title else topic
        ai_name = args.ai_name
        developer_name = args.developer_name
        user_name = args.user_name

    template = generate_template(topic)
    metadata = generate_metadata(topic, conversation_title=conversation_title, ai=ai_name, developer=developer_name, user=user_name)

    heading = f"Generated 35-Prompt Template for {topic}"
    separator = "=" * len(heading)

    print(f"\n{separator}")
    print(heading.center(len(separator)))
    print(f"{separator}\n")
    for question in template:
        print(question)
        print()

    print(f"\n{'='*50}")
    print("Generated Metadata".center(50))
    print(f"{'='*50}\n")
    print(metadata)

if __name__ == "__main__":
    main()