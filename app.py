from flask import Flask, render_template, request, jsonify

app = Flask(__name__)



@app.route('/')

def home():

  return render_template('index.html')

@app.route('/another', methods=['POST'])

def another():
  var1 = request.get_json()
  var2 = request.get_json()

  result = var1['value'] + var2['value']
  
  return jsonify(result=result)



  return render_template('another.html')

if __name__ == '__main__':

  app.run()