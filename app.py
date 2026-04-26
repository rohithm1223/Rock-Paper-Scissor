from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

choices = ['rock', 'paper', 'scissors']
emoji_map = {
    'rock': '🪨',
    'paper': '📄',
    'scissors': '✂️'
}

def get_winner(user, computer):
    if user == computer:
        return 'Draw 🤝'
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'paper' and computer == 'rock') or \
         (user == 'scissors' and computer == 'paper'):
        return 'You win! 🎉'
    else:
        return 'Computer wins! 🤖'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/play', methods=['POST'])
def play():
    user_choice = request.json.get('choice')
    computer_choice = random.choice(choices)
    result = get_winner(user_choice, computer_choice)
    return jsonify({
        'user': user_choice,
        'user_emoji': emoji_map.get(user_choice, ''),
        'computer': computer_choice,
        'computer_emoji': emoji_map.get(computer_choice, ''),
        'result': result
    })

if __name__ == '__main__':
    app.run(debug=True)
