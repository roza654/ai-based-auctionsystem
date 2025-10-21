from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load trained model and encoders
model = joblib.load('price_model.pkl')
le_item = joblib.load('le_item.pkl')
le_type = joblib.load('le_type.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    
    # Encode categorical columns
    item = le_item.transform([data['item']])[0]
    auction_type = le_type.transform([data['auction_type']])[0]

    # Prepare features
    features = [[
        data['openbid'],
        data['bidderrate'],
        data['bid'],
        item,
        auction_type
    ]]

    # Predict price
    pred_price = model.predict(features)[0]
    
    return jsonify({'predicted_price': round(pred_price, 2)})

if __name__ == '__main__':
    app.run(port=5000)
