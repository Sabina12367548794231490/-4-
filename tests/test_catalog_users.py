import pytest

from src import catalog, storage, users


@pytest.fixture(autouse=True)
def test_data(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)
    storage._write("products.json", [{"id": 1, "name": "Моти"}])


def test_search_ignores_case():
    assert catalog.search_products("МОТ")[0]["id"] == 1


def test_search_empty_and_missing():
    assert len(catalog.search_products("")) == 1
    assert catalog.search_products("торт") == []


def test_get_product():
    assert catalog.get_product(1)["name"] == "Моти"
    assert catalog.get_product(9) is None


def test_register():
    users.register_user(1, "Анна", "a@mail.ru")
    assert users.get_user(1)["name"] == "Анна"


@pytest.mark.parametrize("user_id, email", [
    (2, "плохая"), (2, "A@mail.ru"), (1, "b@mail.ru")])
def test_register_errors(user_id, email):
    users.register_user(1, "Анна", "a@mail.ru")
    with pytest.raises(ValueError):
        users.register_user(user_id, "Ия", email)
