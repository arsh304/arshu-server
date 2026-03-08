from flask import Flask, render_template_string, request
import requests, threading, time

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>𝐋3𝐆3𝐍𝐃 𝐀𝐑𝐒𝐇𝐔</title>
    <style>
        body { background: #000; color: #ff0000; font-family: sans-serif; text-align: center; padding: 20px; }
        .box { border: 2px solid #ff0000; padding: 20px; border-radius: 15px; box-shadow: 0 0 20px #ff0000; max-width: 400px; margin: auto; }
        input, textarea { width: 90%; padding: 10px; margin: 10px 0; background: #111; border: 1px solid #444; color: #00ff00; }
        button { width: 95%; padding: 15px; background: #ff0000; color: #fff; font-weight: bold; border: none; cursor: pointer; }
    </style>
</head>
<body>
    <div class="box">
        <h2>𝐋3𝐆3𝐍𝐃 𝐀𝐑𝐒𝐇𝐔 𝐃𝐎𝐖𝐍 𝐇3𝐑3</h2>
        <form method="POST">
            <input type="text" name="token" placeholder="TOKEN / COOKIE" required>
            <input type="text" name="target" placeholder="TARGET ID" required>
            <input type="number" name="delay" placeholder="DELAY" value="10" required>
            <textarea name="messages" rows="5" placeholder="MESSAGES (LINE BY LINE)" required></textarea>
            <button type="submit">ACTIVATE OFFLINE SERVER</button>
        </form>
    </div>
</body>
</html>
'''

def run_attack(token, target, delay, messages):
    while True:
        for msg in messages:
            try:
                url = f"https://graph.facebook.com/v15.0/t_{target}/messages"
                requests.post(url, data={'message': msg, 'access_token': token})
                time.sleep(delay)
            except: time.sleep(10)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        threading.Thread(target=run_attack, args=(
            request.form['token'], request.form['target'], 
            int(request.form['delay']), request.form['messages'].split('\n')
        )).start()
        return "<h1>SYSTEM ACTIVATED! Ab aap phone off kar sakte hain.</h1>"
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=10000)
