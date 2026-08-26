from app.routes.users import create_user


def test_create_user():
    result = create_user("demo")

    assert result["email"] == "demo@example.com"
    assert result["name"] == "Demo User"
