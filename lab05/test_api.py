def register(client):
    r=client.post("/api/v1/auth/register",json={"email":"test@example.com","password":"strongpass"}); assert r.status_code==201; return r.json()
def token(client):
    register(client); r=client.post("/api/v1/auth/login",data={"username":"test@example.com","password":"strongpass"}); assert r.status_code==200; return r.json()["access_token"]
def test_health(client): assert client.get("/api/v1/health").json()=={"status":"ok"}
def test_crud_and_validation(client):
    t=token(client); h={"Authorization":f"Bearer {t}"}
    r=client.post("/api/v1/tasks",headers=h,json={"title":"Learn FastAPI","status":"todo"}); assert r.status_code==201
    task=r.json(); assert client.get("/api/v1/tasks",headers=h).json()[0]["title"]=="Learn FastAPI"
    assert client.patch(f"/api/v1/tasks/{task['id']}",headers=h,json={"status":"done"}).json()["status"]=="done"
    assert client.delete(f"/api/v1/tasks/{task['id']}",headers=h).status_code==204
def test_duplicate_email_and_auth_errors(client):
    register(client); assert client.post("/api/v1/auth/register",json={"email":"test@example.com","password":"strongpass"}).status_code==409
    assert client.post("/api/v1/auth/login",data={"username":"test@example.com","password":"wrongpass"}).status_code==401
def test_structured_validation_error(client):
    r=client.post("/api/v1/auth/register",headers={"X-Request-ID":"req-123"},json={"email":"bad","password":"short"})
    assert r.status_code==422 and r.json()["code"]=="validation_error" and r.json()["request_id"]=="req-123"
def test_unauthorized(client): assert client.get("/api/v1/tasks").status_code==401
