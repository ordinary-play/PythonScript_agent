from agent.storage import save_script


# Dummy function: you should replace with AI API call (OpenAI, Claude, etc.)
def generate_script(topic):
    script = f"""
    Title: {topic}

    Introduction:
    Welcome to our channel! Today, we’ll explore: {topic}.

    Main Content:
    This topic is making news because it impacts the tech industry and beyond.
    We’ll break it down into simple terms and explain why it matters.

    Conclusion:
    Thanks for watching. Don’t forget to like, share, and subscribe for more updates.
    """
    save_script(topic, script.strip())
    return script.strip()
