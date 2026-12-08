def test_login_submit(client):
    response = client.post(
        "/",
        data={
            "email": "test@example.com",
            "password": "test123"
        }
    )
    assert response.status_code == 302
    assert response.headers["Location"] == "/shortlist"

# def test_intentional_failure():
#     assert 1 == 2, "This test is designed to fail"

def test_weekly_shortlist(client):
    response = client.get("/shortlist")
    assert response.status_code == 200

def test_csv_export(client):
    response = client.get("/shortlist?export=csv")
    assert response.status_code == 200
    assert response.mimetype == "text/csv"

def test_invalid_route(client):
    response = client.get("/invalid")
    assert response.status_code == 404