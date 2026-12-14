def test_newcourse(client):
    data = {
    "title": "Object Oriented Programming",
    "course_code": "CS302",
    "credit_hrs": 4,
    "department": "Computer Science"
    }

    response = client.post('/course',json= data)
    assert response.status_code == 200

def test_courseByid(client):

     data = {
        "title": "Object Oriented Programming",
        "course_code": "C302",
        "credit_hrs": 4,
        "department": "Computer Science"
        }
     response = client.post('/course',json = data)
     data = response.json()
     assert response.status_code == 200
     code = data['course_code']

     response2 = client.get('/course/{code}')
     assert response2.status_code == 404

def test_allcourse(client):

     response = client.get("/course")
     assert response.status_code == 200

