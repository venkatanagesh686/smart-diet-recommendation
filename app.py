from flask import Flask, render_template, request
from model import predict_goal

app = Flask(__name__)

def calculate_bmi(weight, height):
    return round(weight / (height ** 2), 2)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    bmi = None
    diet = ""

    if request.method == 'POST':
        age = int(request.form['age'])
        weight = float(request.form['weight'])
        height = float(request.form['height'])

        # BMI
        bmi = calculate_bmi(weight, height)

        # Prediction
        result = predict_goal(age, weight, height)

        # Diet suggestion
        if result == "weight_loss":
            diet = "Eat more vegetables, fruits, avoid junk food."
        elif result == "weight_gain":
            diet = "Eat high-protein foods, milk, eggs, nuts."
        else:
            diet = "Maintain balanced diet with carbs, protein, fats."

    return render_template("index.html", result=result, bmi=bmi, diet=diet)

if __name__ == "__main__":
    app.run(debug=True)