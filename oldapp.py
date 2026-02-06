from flask import Flask, render_template, request, jsonify


app = Flask(__name__)



@app.route("/")

def home():
   return render_template('index.html')
   return "Hello World!"

#@app.route("/test1")

@app.route('/process', methods=['POST'])

def process():
      data = request.get_json()
      result = data['value'] * 2
      return jsonify(result=result)

def test1():
  return "Well it is different!"



if __name__ == '__main__':

   app.run(debug=True)
   