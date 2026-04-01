const API_URL = 'http://127.0.0.1:5000';

document.getElementById('student-form').onsubmit = async function(e) {
    e.preventDefault();
    const ma_sv = document.getElementById('ma_sv').value;
    const ho_ten = document.getElementById('ho_ten').value;
    const gioi_tinh = document.getElementById('gioi_tinh').value;
    const khoa = document.getElementById('khoa').value;
    await fetch(API_URL + '/students', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ma_sv, ho_ten, gioi_tinh, khoa})
    });
    this.reset();
    loadStudents();
    loadBTree();
};

async function loadStudents() {
    const res = await fetch(API_URL + '/students');
    const students = await res.json();
    const tbody = document.querySelector('#students-table tbody');
    tbody.innerHTML = '';
    students.forEach(sv => {
        const tr = document.createElement('tr');
        tr.innerHTML = `<td>${sv.ma_sv}</td><td>${sv.ho_ten}</td><td>${sv.khoa || ''}</td><td>${sv.gioi_tinh}</td><td><button onclick="deleteStudent('${sv.ma_sv}')">Xóa</button></td>`;
        tbody.appendChild(tr);
    });
}

async function deleteStudent(ma_sv) {
    await fetch(API_URL + '/students/' + ma_sv, {method: 'DELETE'});
    loadStudents();
    loadBTree();
}

async function searchStudent() {
    const ma_sv = document.getElementById('search_ma_sv').value;
    const ho_ten = document.getElementById('search_ho_ten').value;
    let url = API_URL + '/students/search?';
    if (ma_sv) url += 'ma_sv=' + encodeURIComponent(ma_sv);
    else if (ho_ten) url += 'ho_ten=' + encodeURIComponent(ho_ten);
    const res = await fetch(url);
    const students = await res.json();
    const tbody = document.querySelector('#students-table tbody');
    tbody.innerHTML = '';
    students.forEach(sv => {
        const tr = document.createElement('tr');
        tr.innerHTML = `<td>${sv.ma_sv}</td><td>${sv.ho_ten}</td><td>${sv.khoa || ''}</td><td>${sv.gioi_tinh}</td><td><button onclick="deleteStudent('${sv.ma_sv}')">Xóa</button></td>`;
        tbody.appendChild(tr);
    });
}

async function loadBTree() {
    const res = await fetch(API_URL + '/btree');
    const btree = await res.json();
    const div = document.getElementById('btree-view');
    div.innerHTML = '';
    if (btree.length === 0) {
        div.innerText = 'Cây rỗng';
        return;
    }
    // Hiển thị dạng danh sách các node
    btree.forEach(([key, value]) => {
        const p = document.createElement('p');
        p.innerText = `Mã SV: ${key} | Họ tên: ${value.ho_ten} | Khoa: ${value.khoa || ''}`;
        div.appendChild(p);
    });
}

// Tải dữ liệu ban đầu
loadStudents();
loadBTree();
