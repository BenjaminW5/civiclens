"""CivicLens: a lightweight Flask host for the visualization portfolio."""
from flask import Flask, render_template

app = Flask(__name__)


@app.get('/')
def home():
    return render_template('hello.html')


@app.get('/index')
@app.get('/index.html')
def population():
    return render_template('index.html')


@app.get('/tables-data')
def education():
    return render_template('tables-data.html')


@app.get('/charts-echarts')
def economy():
    return render_template('charts-echarts.html')


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
