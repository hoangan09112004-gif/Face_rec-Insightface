import pickle
with open("embeddings.pkl", "rb") as f:
    data = pickle.load(f)
print(data)
# Hoàn thiện hệ thống nhận diện khuôn mặt bằng InsightFace