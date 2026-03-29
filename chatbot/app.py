from flask import Flask, request, jsonify, render_template
import json
import requests
import random
import re
from datetime import datetime

app = Flask(__name__)

# Comprehensive Q&A Knowledge base
qa_database = {
    "what is python": "Python is a high-level, interpreted programming language known for its simplicity and readability. It's widely used in web development, data science, AI, and automation. Python emphasizes code readability and has a simple, intuitive syntax.",
    "what is java": "Java is a general-purpose, object-oriented programming language designed to be platform-independent. It's commonly used in enterprise applications, Android development, and large-scale systems. Java runs on the Java Virtual Machine (JVM).",
    "what is html": "HTML (HyperText Markup Language) is the standard markup language used to create web pages. It provides the structure and content of websites, using tags like <div>, <p>, <a> to organize content hierarchically.",
    "what is css": "CSS (Cascading Style Sheets) is used to style and layout web pages. It controls colors, fonts, spacing, and responsive design. CSS works alongside HTML to create visually appealing websites.",
    "what is javascript": "JavaScript is a programming language that runs in web browsers and adds interactivity to websites. It's essential for modern web development and now also runs on servers with Node.js.",
    "what is flask": "Flask is a lightweight Python web framework used to build web applications quickly. It's simple, flexible, and great for beginners. Flask provides routing, request handling, and templating.",
    "what is ai": "AI (Artificial Intelligence) refers to computer systems that can perform tasks that typically require human intelligence, like learning, problem-solving, reasoning, and decision-making. AI includes machine learning, deep learning, and natural language processing.",
    "what is machine learning": "Machine Learning is a branch of AI where computer systems learn from data and improve their performance without being explicitly programmed. It involves training models on datasets to make predictions.",
    "what is deep learning": "Deep Learning is a subset of Machine Learning inspired by the human brain's neural networks. It uses artificial neural networks with multiple layers (hence 'deep') to learn complex patterns.",
    "capital of france": "The capital of France is Paris. It's also the largest city in France and a major center for art, fashion, gastronomy, and culture.",
    "capital of usa": "The capital of the United States is Washington, D.C. It's home to the U.S. government, including the White House, Congress, and Supreme Court.",
    "capital of india": "The capital of India is New Delhi. It's the capital city and is located in northern India.",
    "capital of uk": "The capital of the United Kingdom is London. It's the largest city in the UK and serves as the political and cultural center.",
    "what is covid": "COVID-19 is an infectious disease caused by the coronavirus SARS-CoV-2. It spreads through respiratory droplets and can cause symptoms ranging from mild to severe.",
    "what is bitcoin": "Bitcoin is a decentralized digital currency that operates on blockchain technology. It's the first and most well-known cryptocurrency, created in 2009.",
    "what is blockchain": "Blockchain is a distributed ledger technology that records transactions across multiple computers. Each block contains data and is cryptographically linked to the previous block.",
    "when was python created": "Python was first released in 1991 by Guido van Rossum. The first version (0.9.0) was released in February 1991.",
    "when was the internet invented": "The internet was developed in the late 1960s, with the World Wide Web created in 1989 by Tim Berners-Lee at CERN.",
    "how to learn programming": "To learn programming: 1) Start with fundamentals (variables, loops, functions), 2) Practice consistently with small projects, 3) Learn a language (Python, JavaScript, Java), 4) Build real projects, 5) Join communities and read others' code.",
    "difference between var let const": "In JavaScript: var is function-scoped and can be re-declared, let is block-scoped and cannot be re-declared, const is block-scoped and cannot be changed after assignment.",
    "what is api": "An API (Application Programming Interface) is a set of protocols and tools for building software applications. It specifies how software components should interact.",
    "what is database": "A database is an organized collection of structured data stored and accessed electronically. Popular databases include SQL, MongoDB, PostgreSQL, and MySQL.",
}

# Greeting and casual responses
casual_responses = {
    "hello": "Hello! I'm an AI assistant ready to help. What would you like to know or discuss?",
    "hi": "Hi there! How can I assist you today?",
    "hey": "Hey! What can I help you with?",
    "how are you": "I'm doing great, thanks for asking! I'm here and ready to help with any questions. How are you?",
    "what is your name": "I'm ChatBot, an AI assistant powered by a comprehensive knowledge base. You can ask me about virtually any topic!",
    "who are you": "I'm an intelligent AI chatbot designed to answer questions, provide information, and have meaningful conversations on a wide range of topics.",
    "help": "I can help with many things:\n• **Answer questions** on programming, science, history, technology, geography, and more\n• **Explain concepts** in detail\n• **Provide code examples**\n• **Have conversations** on various topics\n\nJust ask me anything!",
    "what can you do": "I'm equipped with:\n• A comprehensive knowledge base with detailed answers\n• The ability to search for information\n• Conversational AI capabilities\n• Support for follow-up questions\n\nTry asking: 'What is Python?', 'Capital of France?', 'How to learn programming?'",
    "thanks": "You're welcome! Feel free to ask me more questions anytime.",
    "thank you": "Happy to help! Is there anything else you'd like to know?",
    "bye": "Goodbye! It was great chatting with you. Feel free to come back anytime!",
    "goodbye": "See you later! Thanks for the conversation!",
    "good morning": "Good morning! Hope you have a great day. What can I help you with?",
    "good evening": "Good evening! Ready to assist you with anything you need.",
}

def format_response(text):
    """Format response with markdown-like formatting"""
    # Convert markdown-like formatting to HTML
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', text)
    text = re.sub(r'\n', '<br>', text)
    return text

def search_wikipedia(query):
    """Search Wikipedia for answers to questions"""
    try:
        # Wikipedia API endpoint
        url = "https://en.wikipedia.org/w/api.php"
        params = {
            "format": "json",
            "action": "query",
            "titles": query,
            "prop": "extracts",
            "exintro": True,
            "explaintext": True
        }
        
        response = requests.get(url, params=params, timeout=5)
        data = response.json()
        
        # Extract the first page
        pages = data.get("query", {}).get("pages", {})
        if pages:
            page = list(pages.values())[0]
            extract = page.get("extract", "").strip()
            if extract:
                # Return first 400 characters for better answers
                return extract[:400] + "..." if len(extract) > 400 else extract
    except Exception as e:
        return None
    
    return None

def get_response(user_input):
    """Generate intelligent, ChatGPT/Gemini-like responses"""
    user_input_lower = user_input.lower().strip()
    
    # Check casual responses first
    for key, value in casual_responses.items():
        if key in user_input_lower:
            return format_response(value)
    
    # Check Q&A database with flexible matching
    for key, answer in qa_database.items():
        if key in user_input_lower:
            return answer
    
    # Try to search Wikipedia for unknown questions
    question_keywords = ["what is", "who is", "when was", "where is", "what are", "how do", "how to", "capital of", "explain", "tell me about"]
    for keyword in question_keywords:
        if keyword in user_input_lower:
            # Extract search query
            search_query = user_input.replace(keyword, "").strip()
            if search_query:
                result = search_wikipedia(search_query)
                if result:
                    return result
                else:
                    return f"I couldn't find detailed information about '{search_query}' right now. Could you try rephrasing your question or ask me something else?"
    
    # Handle statements and other inputs
    followup_prompts = [
        "That's interesting! Tell me more about it.",
        "I see your point. What else would you like to discuss?",
        "That sounds interesting! Can you provide more context?",
        "I understand. Is there anything specific you'd like to know about this?",
        "Interesting observation! Would you like me to explain more about this topic?",
        "I appreciate the thought. What would you like to explore further?"
    ]
    return random.choice(followup_prompts)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    data = request.get_json()
    user_message = data.get('message', '').strip()
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    bot_response = get_response(user_message)
    
    return jsonify({
        'user_message': user_message,
        'bot_response': bot_response
    })

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)