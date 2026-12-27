from sklearn.tree import DecisionTreeClassifier

data = []
labels = []

for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz":
    data.append([ord(ch)])
    labels.append("English Alphabet")

for ch in "ابتثجحخدذرزژسشصضطظعغفقکگلمنوہھءیے":
    data.append([ord(ch)])
    labels.append("Urdu Letter")

for ch in "0123456789":
    data.append([ord(ch)])
    labels.append("Maths Number")

for ch in "+-*/=%@#&!?":
    data.append([ord(ch)])
    labels.append("Symbol")

model = DecisionTreeClassifier()
model.fit(data, labels)
print("Model trained successfully!")

while True:
    text = input("Kuch bhi likho (q = band): ")
    if text == "q":
        break
    for ch in text:
        if ch != " ":
            print(ch, "->", model.predict([[ord(ch)]])[0])
