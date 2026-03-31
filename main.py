from src.preprocess import preprocess
from src.train import train_model

X = [[1], [2], [3], [4]]
y = [2, 4, 6, 8]

X_processed = preprocess([x[0] for x in X])
X_processed = [[x] for x in X_processed]

train_model(X_processed, y)

print("Pipeline completed")