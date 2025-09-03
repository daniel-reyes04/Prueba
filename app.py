import json
from flask import Flask, jsonify, request

app = Flask(__name__)

def load_students():
    try:
        with open('students.json', 'r') as f:
            students = json.load(f)
    except FileNotFoundError:
        return []
    return students

def save_students(students):
    with open('students.json', 'w') as f:
        json.dump(students, f, indent=4)
    
@app.route('/students', methods=['GET'])
def get_students():
    students = load_students()
    return jsonify(students)

@app.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    students = load_students()
    initial_length = len(students)
    students = [student for student in students if student.get('id') != student_id]
    
    if len(students) < initial_length:
        save_students(students)
        return jsonify({'message': f'Student with id {student_id} deleted successfully'}), 200
    else:
        return jsonify({'error': 'Student not found'}), 404

@app.route('/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    students = load_students()
    new_data = request.get_json()
    
    if not new_data:
        return jsonify({'error': 'No data provided'}), 400
        
    for student in students:
        if student.get('id') == student_id:
            student.update(new_data)
            save_students(students)
            return jsonify(student), 200
            
    return jsonify({'error': 'Student not found'}), 404
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
