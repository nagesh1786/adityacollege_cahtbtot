from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import importlib
import sys
from chatbot import CollegeChatbot

app = Flask(__name__)
CORS(app)

# Initialize the chatbot (will be reinitialized in debug mode)
chatbot = None

@app.route('/')
def home():
    """Render the main chatbot interface"""
    response = app.make_response(render_template('index.html'))
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

def get_chatbot():
    """Get or create chatbot instance"""
    global chatbot
    if chatbot is None:
        # Reload modules in debug mode
        if app.debug:
            if 'knowledge_base' in sys.modules:
                importlib.reload(sys.modules['knowledge_base'])
            if 'chatbot' in sys.modules:
                importlib.reload(sys.modules['chatbot'])
        chatbot = CollegeChatbot()
    return chatbot

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages from the frontend"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'success': False,
                'error': 'Empty message'
            }), 400
        
        # Get response from chatbot
        current_chatbot = get_chatbot()
        bot_response = current_chatbot.get_response(user_message)
        
        return jsonify({
            'success': True,
            'response': bot_response
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'College Chatbot is running!'
    })

@app.route('/test-college')
def test_college():
    """Test endpoint to check college information"""
    current_chatbot = get_chatbot()
    college_info = current_chatbot.get_college_info()
    return jsonify({
        'college_info': college_info,
        'test_greeting': current_chatbot.get_response('hello')
    })

@app.route('/reload')
def reload_chatbot():
    """Force reload the chatbot"""
    global chatbot
    chatbot = None
    return jsonify({'message': 'Chatbot reloaded successfully!'})

if __name__ == '__main__':
    # Create static and templates directories if they don't exist
    os.makedirs('static', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    
    # Get port from environment variable for deployment platforms
    port = int(os.environ.get('PORT', 8080))
    
    print("🤖 Starting College Chatbot...")
    print(f"📍 Access the chatbot at: http://localhost:{port}")
    print(f"🔧 Health check at: http://localhost:{port}/health")
    
    app.run(debug=True, host='0.0.0.0', port=port)
