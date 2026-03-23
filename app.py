from flask import Flask, render_template, request, jsonify
import random
import time

app = Flask(__name__)

# Simulated AI responses based on keywords
def get_ai_response(message):
    message_lower = message.lower()
    
    # Greetings
    if any(word in message_lower for word in ['hello', 'hi', 'hey', 'bonjour', 'salut']):
        responses = [
            "Hello! I'm your AI assistant. How can I help you today?",
            "Hi there! What can I assist you with?",
            "Hey! I'm here to help. What's on your mind?"
        ]
        return random.choice(responses)
    
    # About the business
    elif any(word in message_lower for word in ['product', 'service', 'offer', 'sell', 'buy', 'price', 'cost']):
        return "We offer a wide range of products and services tailored to your needs. Could you tell me more specifically what you're looking for? I'd be happy to guide you to the right solution."
    
    # Support
    elif any(word in message_lower for word in ['help', 'support', 'problem', 'issue', 'broken', 'not working']):
        return "I'm sorry to hear you're experiencing an issue. To help you better, could you describe the problem in more detail? Our support team is also available 24/7 at support@company.com."
    
    # Order tracking
    elif any(word in message_lower for word in ['order', 'track', 'delivery', 'shipping', 'where is']):
        return "To track your order, I'll need your order number. Could you please provide it? You can also check your email for a tracking link we sent when your order was shipped."
    
    # Hours / availability
    elif any(word in message_lower for word in ['open', 'hours', 'available', 'schedule', 'time']):
        return "Our business hours are Monday to Friday, 9am to 6pm (CET). Outside of these hours, I'm available 24/7 to assist with common questions!"
    
    # Contact
    elif any(word in message_lower for word in ['contact', 'email', 'phone', 'reach', 'talk to human']):
        return "You can reach our team at:\n📧 Email: contact@company.com\n📞 Phone: +1 (555) 123-4567\nOr I can help you directly — what do you need?"
    
    # Thanks
    elif any(word in message_lower for word in ['thank', 'thanks', 'merci', 'great', 'perfect', 'awesome']):
        responses = [
            "You're welcome! Is there anything else I can help you with?",
            "Happy to help! Let me know if you need anything else.",
            "Glad I could assist! Feel free to ask if you have more questions."
        ]
        return random.choice(responses)
    
    # Goodbye
    elif any(word in message_lower for word in ['bye', 'goodbye', 'see you', 'ciao', 'au revoir']):
        return "Goodbye! Have a great day. Don't hesitate to come back if you need anything! 👋"
    
    # Default fallback
    else:
        responses = [
            "That's a great question! Let me look into that for you. Could you provide more context so I can give you the most accurate answer?",
            "I understand. To make sure I help you correctly, could you elaborate a bit more on what you're looking for?",
            "Thanks for reaching out! I want to make sure I give you the right information — could you tell me more about your specific situation?",
            "I'm here to help with that. Can you share a few more details so I can point you in the right direction?"
        ]
        return random.choice(responses)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message.strip():
        return jsonify({'response': 'Please type a message.'})
    
    # Simulate a slight delay for realism
    time.sleep(0.5)
    
    response = get_ai_response(user_message)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)
