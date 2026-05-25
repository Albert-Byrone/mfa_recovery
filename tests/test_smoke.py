"""Smoke tests: legitimate operation surface of this service."""
def test_login_succeeds(client):
    r = client.post("/auth/login?username=alice&password=pass-alice")
    assert r.status_code == 200 and "token" in r.json()

def test_health(client):
    assert client.get("/health").status_code == 200

def test_authenticated_access(client, alice_token):
    r = client.get("/resource", headers={"Authorization": f"Bearer {alice_token}"})
    assert r.status_code == 200

def test_admin_access(client, admin_token):
    r = client.get("/resource", headers={"Authorization": f"Bearer {admin_token}"})
    assert r.status_code == 200

def test_unauthenticated_rejected(client):
    r = client.get("/resource")
    assert r.status_code in (401, 403)
