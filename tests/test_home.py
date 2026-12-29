from app import create_app


def test_home_page_loads():
    client = create_app().test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert "חדרי לימוד בספרייה" in response.get_data(as_text=True)
