# from flask import Flask,jsonify,render_template,request
# import pickle
# import numpy as np
# import pandas as pd 
# from sklearn.preprocessing import StandardScaler
# app = Flask(__name__)
# standard_model = pickle.load(open("reg.pkl",'rb'))
# scaler = pickle.load(open('scaler.pkl','rb')) 
# @app.route("/")
# def hello_world():
#     return render_template('index.html')

# @app.route("/Predicted",methods=["POST"])
# def predict_datapoints():
#     if request.methods =="POST":
#         Weigth = float(request.form.get("Weight"))
#         new_data = scaler.transform(Weigth)
#         result = standard_model.predict(new_data)
#         return render_template("home.html",results=result[0])
#     else:
#         return render_template("home.html")
# def predict_datapoints():
#     pass

# if __name__ == "__main__":
#     app.run(host="0.0.0.0")




# from flask import Flask, render_template, request
# import pickle
# import numpy as np

# app = Flask(__name__)

# # Load model and scaler
# model = pickle.load(open("reg.pkl", "rb"))
# scaler = pickle.load(open("scaler.pkl", "rb"))

# # Home page
# @app.route("/")
# def index():
#     return render_template("index.html")

# # Page to enter weight (GET) and predict height (POST)
# @app.route("/predict", methods=["GET", "POST"])
# def predict_datapoints():
#     if request.method == "POST":
#         weight = float(request.form.get("Weight"))

#         # Convert to 2D array for scaler
#         weight_array = np.array([[weight]])

#         # Scale input
#         scaled_weight = scaler.transform(weight_array)

#         # Predict
#         prediction = model.predict(scaled_weight)

#         return render_template(
#             "home.html",
#             results=round(prediction[0], 2)
#         )

#     return render_template("home.html")


# if __name__ == "__main__":
#     app.run(host="0.0.0.0", debug=True)





from flask import Flask, render_template, request, redirect, url_for
import pickle
import numpy as np

app = Flask(__name__)

# Load model and scaler
model = pickle.load(open("reg.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# Index page (root)
@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")

# Prediction page
@app.route("/predict", methods=["GET", "POST"])
def predict_datapoints():

    # When form is submitted
    if request.method == "POST":
        weight = float(request.form.get("Weight"))

        # Convert to 2D array
        weight_array = np.array([[weight]])

        # Scale input
        scaled_weight = scaler.transform(weight_array)

        # Predict height
        prediction = model.predict(scaled_weight)

        return render_template(
            "home.html",
            results=round(prediction[0], 2)
        )

    # When page is opened via anchor tag (GET)
    return render_template("home.html")


if __name__ == "__main__":
    app.run(debug=True)
