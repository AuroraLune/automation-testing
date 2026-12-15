import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_lay_bai_viet_thanh_cong():
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200
    data = response.json() #trả về dict
    assert data["id"] == 1 

def test_lay_bai_viet_khong_ton_tai():
    response = requests.get(f"{BASE_URL}/posts/99999")

    assert response.status_code == 404

def test_tao_bai_viet_moi():
    data = {"title": "automation", "body": "noi dung", "userId": 1}

    response = requests.post(f"{BASE_URL}/posts", json=data)

    assert response.status_code == 201
    assert response.json()["title"] == "automation"

def test_lay_danh_sach():
    response = requests.get(f"{BASE_URL}/posts")

    assert response.status_code == 200
    assert len(response.json()) > 0

def test_xoa_bai_viet():
    response = requests.delete(f"{BASE_URL}/posts/1")

    assert response.status_code == 200

def test_sua_bai_viet():
    data = {"id": 1, "title": "new title", "body": "new body", "userId": 1}
    response = requests.put(f"{BASE_URL}/posts/1", json=data)

    assert response.status_code == 200
    assert response.json()["title"] == "new title"

def test_loc_bai_viet_theo_user():
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1})

    assert response.status_code == 200
    assert len(response.json()) > 0
    for post in response.json():
        assert post["userId"] == 1

@pytest.mark.parametrize("post_id", [1,2,50,100])
def test_bai_viet_ton_tai(post_id):
    response = requests.get(f"{BASE_URL}/posts/{post_id}")

    assert response.status_code == 200
    assert response.json()["id"] == post_id

@pytest.mark.parametrize("post_id", [-1, 0, 101])
def test_bai_viet_khong_ton_tai(post_id):
    response = requests.get(f"{BASE_URL}/posts/{post_id}")

    assert response.status_code == 404