from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# In-memory storage
students = []
next_id = 1


# Home Route
@app.route('/')
def home():
    return "Student API is running successfully"


# CREATE Student
@app.route('/students', methods=['POST'])
def create_student():
    global next_id
    data = request.get_json()

    student = {
        "id": next_id,
        "name": data.get("name"),
        "age": data.get("age"),
        "course": data.get("course")
    }

    students.append(student)
    next_id += 1

    return jsonify(student), 201


# GET All Students
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students), 200


# GET Student by ID
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    for student in students:
        if student["id"] == id:
            return jsonify(student), 200
    return jsonify({"message": "Student not found"}), 404


# UPDATE Student
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json()

    for student in students:
        if student["id"] == id:
            student["name"] = data.get("name", student["name"])
            student["age"] = data.get("age", student["age"])
            student["course"] = data.get("course", student["course"])
            return jsonify(student), 200

    return jsonify({"message": "Student not found"}), 404


# DELETE Student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    global students
    students = [s for s in students if s["id"] != id]
    return jsonify({"message": "Student deleted"}), 200


# Important for Render deployment
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)