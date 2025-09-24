import os
import logging
from datetime import datetime
from flask import Flask, jsonify
from threading import Thread

logging.basicConfig(level=logging.DEBUG)

# Flask app for keeping the bot alive
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")

@app.route('/')
def index():
    """Main endpoint for the RewardsBot keep-alive server"""
    return jsonify({
        'bot': 'RewardsBot',
        'status': 'online',
        'message': 'Discord RewardsBot is running',
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    })

@app.route('/ping')
def ping():
    """Ping endpoint to keep Render/hosting services awake"""
    return jsonify({
        'status': 'ok',
        'message': 'Discord RewardsBot is alive',
        'timestamp': datetime.utcnow().isoformat() + 'Z',
        'service': 'discord-rewards-bot'
    })

@app.route('/health')
def health():
    """Health check endpoint for monitoring services"""
    try:
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat() + 'Z',
            'service': 'discord-rewards-bot',
            'version': '1.0.0',
            'features': ['discord_bot', 'user_rewards', 'postgresql_db']
        })
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.utcnow().isoformat() + 'Z',
            'service': 'discord-rewards-bot',
            'error': str(e)
        }), 500

@app.route('/status')
def status():
    """Status endpoint with detailed bot information"""
    return jsonify({
        'bot_name': 'RewardsBot',
        'status': 'running',
        'uptime_check': True,
        'database': 'postgresql',
        'features': {
            'user_rewards': True,
            'slash_commands': True,
            'database_persistence': True
        },
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    })

def run_server():
    """Run the Flask server"""
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

def keep_alive():
    """Start the Flask server in a separate thread"""
    server_thread = Thread(target=run_server)
    server_thread.daemon = True
    server_thread.start()
    print(f"Keep-alive server started for RewardsBot")

if __name__ == "__main__":
    run_server()
