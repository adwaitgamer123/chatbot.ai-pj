def chatbot_response(user_input):
    for pattern, response in responses.items():
        if re.search(pattern, user_input, re.IGNORECASE):
            return response
    return "I'm sorry, I didn't understand that. Can you rephrase?"

