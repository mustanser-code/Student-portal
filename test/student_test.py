def test_newstudent(client):

    response = client.post('/',
            json={
  "full_name": "mustanser",
  "cgpa": 3.13,
  "phone": "03495197159",
  "email": "mustanser@gmail.com",
  "registration_no": "2512298"
})
    assert response.status_code == 201
    assert response.json()['full_name'] == 'mustanser'

def test_getstudent(client):

    response = client.get('/student')
    assert response.status_code == 200
    assert isinstance(response,list)
    
