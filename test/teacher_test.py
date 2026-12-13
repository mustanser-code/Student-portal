def test_new_teacher(client):

    data = {

    "full_name": "Ali Ahmed",
    "phone": "03001234567",
    "email": "ali.ahmed@gmail.com",
    "employee_id": 1001,
    "designation": "Lecturer"
}
    output =client.post('/teacher',json= data)
    assert output.status_code == 201

def test_teacher_byid(client):

    data = {
       
    "full_name": "Ali Ahmed",
    "phone": "03001234567",
    "email": "ali.ahmed@gmail.com",
    "employee_id": 1001,
    "designation": "Lecturer"
    }
    response = client.post('/teacher',json = data)
    assert response.status_code == 201 
    teacher_id = response.json()['id']
    extract = client.get(f"/teacher/{teacher_id}")
    assert extract.status_code == 200
    assert extract.json()['id'] == teacher_id
    assert extract.json()['full_name'] == "Ali Ahmed"


def test_deletebyid(client):

    data ={  
        "full_name": "Ali Ahmed",
        "phone": "03001234567",
        "email": "ali.ahmed@gmail.com",
        "employee_id": 1001,
        "designation": "Lecturer"
    }
    result = client.post('/teacher',json= data)
    assert result.status_code == 201

    tech_id = result.json()['id']

    check = client.delete(f'/teacher/{tech_id}')

    assert check.status_code == 200

    verify = client.get(f'/teacher/{tech_id}')

    assert verify.status_code == 404

def test_allteacher(client):

    response = client.get('/teacher')
    assert response.status_code == 200
    data = response.json()

    assert isinstance(data,list)
