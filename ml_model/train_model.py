import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load dataset
data = pd.read_csv("auction_data.csv")

# Encode categorical columns: 'item' and 'auction_type'
le_item = LabelEncoder()
data['item'] = le_item.fit_transform(data['item'])

le_type = LabelEncoder()
data['auction_type'] = le_type.fit_transform(data['auction_type'])

# Select features
features = ['openbid', 'bidderrate', 'bid', 'item', 'auction_type']
X = data[features]
y = data['price']  # Target variable

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model & encoders
joblib.dump(model, 'price_model.pkl')
joblib.dump(le_item, 'le_item.pkl')
joblib.dump(le_type, 'le_type.pkl')

print("✅ Model trained and saved successfully!")
