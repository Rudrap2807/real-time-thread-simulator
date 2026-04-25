from flask import Flask, render_template, request, jsonify
import threading
import time

app = Flask(__name__)

threads_data = []
lock = threading.Lock()

def run_thread(thread_id):
    for i in range(1, 101):
        time.sleep(0.05)
        with lock:
            threads_data[thread_id]['progress'] = i
            threads_data[thread_id]['status'] = "Running"

    with lock:
        threads_data[thread_id]['status'] = "Completed"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/start', methods=['POST'])
def start():
    global threads_data
    data = request.json
    n = int(data['threads'])

    threads_data = []

    for i in range(n):
        threads_data.append({
            "name": f"Thread {i+1}",
            "progress": 0,
            "status": "Waiting"
        })

    for i in range(n):
        t = threading.Thread(target=run_thread, args=(i,))
        t.start()

    return jsonify({"message": "Started"})

@app.route('/status')
def status():
    return jsonify(threads_data)

@app.route('/reset')
def reset():
    global threads_data
    threads_data = []
    return jsonify({"message": "Reset"})

if __name__ == '__main__':
    app.run(debug=True)
