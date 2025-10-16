from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
      <head>
        <title>Bhusidi Liquor</title>
        <style>
          body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #4b0000, #000);
            color: white;
            text-align: center;
            padding: 100px;
          }
          h1 {
            font-size: 48px;
            color: #ffcc00;
          }
          p {
            font-size: 20px;
          }
          button {
            padding: 10px 20px;
            font-size: 18px;
            border: none;
            background-color: #ffcc00;
            color: black;
            border-radius: 10px;
            cursor: pointer;
          }
          button:hover {
            background-color: #fff200;
          }
        </style>
      </head>
      <body>
        <h1>🍾 Welcome to Bhusidi Liquor 🍾</h1>
        <p>Your trusted destination for premium liquor collections.</p>
        <button onclick="alert('Thank you for visiting Bhusidi!')">Explore Now</button>
      </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
