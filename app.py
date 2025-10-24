
from flask import Flask, render_template, request, jsonify
from models.timer import SimpleTimer


app = Flask(__name__)

# グローバルタイマーインスタンス
pomodoro_timer = SimpleTimer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/timer/start', methods=['POST'])
def start_timer():
    pomodoro_timer.start()
    return jsonify({'status': 'started'})

@app.route('/api/timer/reset', methods=['POST'])
def reset_timer():
    pomodoro_timer.reset()
    return jsonify({'status': 'reset'})

@app.route('/api/timer/status')
def timer_status():
    status = pomodoro_timer.get_status()
    return jsonify(status)

if __name__ == '__main__':
    app.run(debug=True)
