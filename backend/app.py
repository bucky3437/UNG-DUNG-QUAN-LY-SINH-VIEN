import random
from flask import Flask, request, jsonify
from flask_cors import CORS
from btree import BTree

app = Flask(__name__)
CORS(app)

btree = BTree(t=3)
students = []

FACULTIES = ["KHMT", "TTNT", "ATTT", "KTPM", "PMCL", "KHCL", "KHBC"]


def init_sample_students(count: int = 10):
    existing_ids = set()
    while len(existing_ids) < count:
        x_digit = random.randint(0, 9)
        tail = random.randint(0, 9999)
        ma_sv = f"2{x_digit}52{tail:04d}"
        if ma_sv in existing_ids:
            continue
        existing_ids.add(ma_sv)
        student = {
            "ma_sv": ma_sv,
            "ho_ten": f"Sinh viên {len(existing_ids)}",
            "gioi_tinh": random.choice(["Nam", "Nữ"]),
            "khoa": random.choice(FACULTIES),
        }
        students.append(student)
        btree.insert(student["ma_sv"], student)


init_sample_students()

def student_to_dict(student):
    return {
        'ma_sv': student['ma_sv'],
        'ho_ten': student['ho_ten'],
        'gioi_tinh': student['gioi_tinh'],
        'khoa': student.get('khoa')
    }

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify([student_to_dict(sv) for sv in students])

@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    student = {
        'ma_sv': data['ma_sv'],
        'ho_ten': data['ho_ten'],
        'gioi_tinh': data['gioi_tinh'],
        'khoa': data.get('khoa')
    }
    students.append(student)
    btree.insert(student['ma_sv'], student)
    return jsonify({'message': 'Thêm thành công', 'student': student_to_dict(student)})

@app.route('/students/<ma_sv>', methods=['DELETE'])
def delete_student(ma_sv):
    global students, btree
    students = [sv for sv in students if sv['ma_sv'] != ma_sv]

    # Xây lại B-Tree từ danh sách sinh viên còn lại để phản ánh việc xóa trên index
    new_tree = BTree(t=3)
    for sv in students:
        new_tree.insert(sv['ma_sv'], sv)
    btree = new_tree

    return jsonify({'message': 'Đã xóa trên bảng gốc và cập nhật B-Tree'})

@app.route('/students/search', methods=['GET'])
def search_student():
    ma_sv = request.args.get('ma_sv')
    ho_ten = request.args.get('ho_ten')
    if ma_sv:
        sv = btree.search(ma_sv)
        if sv:
            return jsonify([student_to_dict(sv)])
        else:
            return jsonify([])
    elif ho_ten:
        result = [sv for sv in students if ho_ten.lower() in sv['ho_ten'].lower()]
        return jsonify([student_to_dict(sv) for sv in result])
    else:
        return jsonify([])

@app.route('/btree', methods=['GET'])
def get_btree():
    return jsonify(btree.traverse())

if __name__ == '__main__':
    app.run(debug=True)
