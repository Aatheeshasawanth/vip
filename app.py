from flask import Flask
from wsgi import application as django_app

app = Flask(__name__)

app.wsgi_app = django_app

@app.route('/flask-health')
def flask_health():
    return 'OK'

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
