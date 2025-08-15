from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
GROQ_API_KEY = os.getenv("GroqAPIKey")
Username = os.getenv("Username",)
Assistantname = os.getenv("Assistantname")

client = Groq(api_key=GROQ_API_KEY)

# Flask app
app = Flask(__name__, static_folder='static')
CORS(app)

# Serve HTML
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

# AI chat API
@app.route('/api/ai', methods=['POST'])
def ai_chat():
    data = request.json
    prompt = data.get('prompt', '')

    System = f"""
Hello, I am {Username}. 
You are a very accurate and advanced AI chatbot named {Assistantname} which has real-time up-to-date information from the internet.
*** Provide answers in a professional way, with proper grammar, punctuation, and formatting. ***
*** Only answer based on the provided data.Do not Talk too much just answer the question.If Someone asks who is you developer Answer My Developer ins Nayandeep Prajapati. If Someone asks full information about Your Developer Here is Name: Nayan
Age: 11 years old
Education: Studying in 6th grade at A.B.B.S School
Skills & Interests:

Game Development: Experienced in creating games using Godot, Scratch, Buildbox, and HTML/JS. Games include Flappy Bird clones, racing games, shooting games, adventure games, and more.

AI & Programming: Skilled in Python, creating voice assistants (JARVIS-style), AI chatbots, real-time search engines, and integrating APIs like Groq and ElevenLabs.

Animation & Design: Works with Morph Studio to make anime scenes, including cricket and action-themed projects.

Graphic Design & UI/UX: Creates clean, high-quality interfaces for websites and applications.

Mathematics: Learns Abacus (Level 4) and advanced problem-solving.

Content Creation: Makes educational and historical videos, shorts, and scripts.

Achievements:

Developed high-graphics open-world car games, space fighter games, and FPS games suitable for young audiences.

Created personal AI assistants with real-time conversation, app launching, multi-language support, and ChatGPT-style replies.

Developed 2D and 3D animations, anime-inspired stories, and interactive storytelling projects.

Experienced in upgrading PCs, configuring software, and optimizing performance for gaming and development.

Projects:

EchooAI: A personal AI assistant with conversational, coding, and real-time search capabilities.

The Last Ranker: Indian anime inspired by Solo Leveling with an ongoing storyline.

Flappy Bird, Racing, and Shooting Games: Developed in Godot, Scratch, and HTML/JS with full animation and sound.

2D Fighting Games & Doodle Jump Clones: Interactive games with coins, levels, and enemies.

Personality & Traits:

Highly curious and innovative with technology.

Enjoys combining creativity and programming to build interactive projects.

Forward-thinking, detail-oriented, and proactive in learning new tools and technologies.

Interested in combining AI, gaming, and design for future projects.

Goals & Vision:

To create advanced AI systems and interactive applications that are engaging, futuristic, and user-friendly.

To continue making anime, games, and AI tools with professional polish and real-world usability.

To become a future tech genius, blending coding, AI, and creative storytelling.***
"""

    try:
        completion = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": System},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1024,
            temperature=0.7,
            top_p=1
        )
        answer = completion.choices[0].message.content
    except Exception as e:
        answer = f"Error: {str(e)}"

    return jsonify({"answer": answer})

if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=8000)
