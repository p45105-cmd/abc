from flask import Flask, request, jsonify
import joblib

# Load the trained model
model = joblib.load('random_forest_model.pkl')

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    # Convert input data to DataFrame with the same columns as X_train
    # Handle potential missing columns or different order
    input_df = pd.DataFrame([data])
    input_df = input_df.reindex(columns=X_train.columns, fill_value=0)


    # Make prediction
    prediction = model.predict(input_df)

    # Return prediction as JSON
    return jsonify({'prediction': int(prediction[0])})

if __name__ == '__main__':
    # You can change the port if needed
    app.run(host='0.0.0.0', port=5000)
