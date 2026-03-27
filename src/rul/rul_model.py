def predict_rul(vibration):
    return max(0, int(10 - vibration*10))
