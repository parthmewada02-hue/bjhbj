"""
Quick test script to verify all API endpoints
"""
import sys
from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    print("✓ Health check passed")

def test_campaigns():
    # GET campaigns
    response = client.get("/api/campaigns")
    assert response.status_code == 200
    assert "not implemented" in response.json()["status"]
    print("✓ GET /api/campaigns passed")
    
    # GET campaign by ID
    response = client.get("/api/campaigns/123")
    assert response.status_code == 200
    assert "/campaigns/123" in response.json()["path"]
    print("✓ GET /api/campaigns/{id} passed")

def test_calculate():
    payload = {
        "insurance_type": "health",
        "age": 30,
        "coverage_amount": 100000
    }
    response = client.post("/api/calculate", json=payload)
    assert response.status_code == 200
    assert "not implemented" in response.json()["status"]
    print("✓ POST /api/calculate passed")

def test_generate_image():
    payload = {
        "prompt": "test image",
        "style": "professional"
    }
    response = client.post("/api/generate-image", json=payload)
    assert response.status_code == 200
    assert "not implemented" in response.json()["status"]
    print("✓ POST /api/generate-image passed")

def test_creative():
    # Compose creative
    payload = {
        "campaign_id": 1,
        "format": "social_media_post"
    }
    response = client.post("/api/compose-creative", json=payload)
    assert response.status_code == 200
    assert "not implemented" in response.json()["status"]
    print("✓ POST /api/compose-creative passed")
    
    # Get creative by ID
    response = client.get("/api/creatives/456")
    assert response.status_code == 200
    assert "/creatives/456" in response.json()["path"]
    print("✓ GET /api/creatives/{id} passed")

if __name__ == "__main__":
    try:
        test_health()
        test_campaigns()
        test_calculate()
        test_generate_image()
        test_creative()
        print("\n✓ All tests passed!")
        sys.exit(0)
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)
