# Writing test function for student post endpoints 

def test_newstudent(client):

    student_data= {

        "full_name": "Ali Khan",
        "cgpa": 3.50,
        "phone": "03001234567",
        "email": "ali@example.com",
        "registration_no": "SP24-001"
    }
    response = client.post(
        '/student',json = student_data
    )
    assert response.status_code == 201
    data = response.json()

    assert data["full_name"] == "Ali Khan"
    assert data["cgpa"] == 3.50
    assert data["email"] == "ali@example.com"

def test_allstudent(client):

    response = client.get('/student')

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data,list)

def test_deletestudent(client):

    student_data = {

        "full_name": "Ali Khan",
        "cgpa": 3.50,
        "phone": "03001234567",
        "email": "ali@example.com",
        "registration_no": "SP24-001"
    }

    response = client.post(
        '/student', json = student_data
    )
    assert response.status_code == 201
    data = response.json()

    student_id  = data['id']
    response = client.delete(f'/student/{student_id}')

    assert response.status_code == 200
    check = client.get(f'/student/{student_id}')
    assert check.status_code == 404

def test_by_id(client):

    student_data = {
        "full_name": "Ali Khan",
                "cgpa": 3.50,
                "phone": "03001234567",
                "email": "ali@example.com",
                "registration_no": "SP24-001"
    }
    response = client.post(
        '/student',json = student_data
    )
    assert response.status_code == 201
    data = response.json()

    student_id = data['id']

    response = client.get(f'/student/{student_id}')

def test_id_bynone_exist(client):

    response = client.get('/student/20')
    assert response.status_code == 404

    