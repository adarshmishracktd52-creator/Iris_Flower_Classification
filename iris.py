print("Hello Iris Flower Project")


from sklearn.datasets import load_iris

iris = load_iris()

print(iris.data)

from sklearn.datasets import load_iris
iris = load_iris()
print(iris.data)
print(iris.data)
print(iris.data[:5])
from sklearn.datasets import load_iris

iris = load_iris()

print(iris.data[:5])
print("Feature Names:")
print(iris.feature_names)

print("Flower Names:")
print(iris.target_names)
from sklearn.datasets import load_iris

iris = load_iris()

print("First 5 Flowers:")
print(iris.data[:5])

print("Feature Names:")
print(iris.feature_names)

print("Flower Names:")
print(iris.target_names)
X = iris.data
y = iris.target
from sklearn.datasets import load_iris

# Load dataset
iris = load_iris()

# Input data
X = iris.data

# Output data
y = iris.target

print("Input Data:")
print(X[:5])

print("Output Data:")
print(y[:5])
print("Input Shape:", X.shape)
print("Output Shape:", y.shape)
from sklearn.datasets import load_iris

# Load dataset
iris = load_iris()

# Input
X = iris.data

# Output
y = iris.target

print("Input Data:")
print(X[:5])

print("Output Data:")
print(y[:5])

print("Input Shape:", X.shape)
print("Output Shape:", y.shape)
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
X = iris.data
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load dataset
iris = load_iris()

# Input data
X = iris.data

# Output data
y = iris.target

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Input Shape:", X_train.shape)
print("Testing Input Shape:", X_test.shape)

print("Training Output Shape:", y_train.shape)
print("Testing Output Shape:", y_test.shape)
random_state=42
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier()
model.fit(X_train, y_train)
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Step 1: Load Dataset
iris = load_iris()

# Step 2: Input and Output
X = iris.data
y = iris.target

# Step 3: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Step 4: Create Machine Learning Model
model = RandomForestClassifier()

# Step 5: Train the Model
model.fit(X_train, y_train)

print("Model Training Completed Successfully!")
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("Predicted Values:")
print(y_pred)
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Step 1: Load Dataset
iris = load_iris()

# Step 2: Input and Output
X = iris.data
y = iris.target

# Step 3: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Step 4: Create Model
model = RandomForestClassifier()

# Step 5: Train Model
model.fit(X_train, y_train)

print("Model Training Completed Successfully!")

# Step 6: Make Predictions
y_pred = model.predict(X_test)

print("Predicted Values:")
print(y_pred)
print("Actual Values:")
print(y_test)

print("Predicted Values:")
print(y_pred)
from sklearn.metrics import accuracy_score
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Step 1: Load Dataset
iris = load_iris()

# Step 2: Separate Input and Output
X = iris.data
y = iris.target

# Step 3: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Step 4: Create Model
model = RandomForestClassifier()

# Step 5: Train Model
model.fit(X_train, y_train)

print("Model Training Completed Successfully!")

# Step 6: Make Predictions
y_pred = model.predict(X_test)

# Step 7: Calculate Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)
new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
flower_name = iris.target_names[prediction[0]]

print("Predicted Flower:", flower_name)
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Step 1: Load Dataset
iris = load_iris()

# Step 2: Separate Input and Output
X = iris.data
y = iris.target

# Step 3: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Step 4: Create Model
model = RandomForestClassifier()

# Step 5: Train Model
model.fit(X_train, y_train)

print("Model Training Completed Successfully!")

# Step 6: Make Predictions
y_pred = model.predict(X_test)

# Step 7: Calculate Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# Step 8: Predict New Flower
new_flower = [[5.1, 3.5, 1.4, 0.2]]

prediction = model.predict(new_flower)

flower_name = iris.target_names[prediction[0]]

print("Predicted Flower:", flower_name)
