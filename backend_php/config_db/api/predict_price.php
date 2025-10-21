<?php
$data = [
    'openbid' => 2000,
    'bidderrate' => 4.5,
    'bid' => 10,
    'item' => 'Electronics',
    'auction_type' => 'English'
];

$ch = curl_init('http://127.0.0.1:5000/predict');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);

$response = curl_exec($ch);
curl_close($ch);

$result = json_decode($response, true);
echo "💰 Predicted Selling Price: ₹" . $result['predicted_price'];
?>
