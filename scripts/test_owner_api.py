import requests
import json

BASE_URL = "http://localhost:8080"

class TestOwnerAPI:
    
    def test_get_all_owners(self):
        """测试获取所有主人"""
        response = requests.get(f"{BASE_URL}/owners")
        assert response.status_code == 200
        print(f"✓ GET /owners 成功，返回 {len(response.json())} 条记录")
        
    def test_create_owner(self):
        """测试创建主人"""
        new_owner = {
            "firstName": "测试",
            "lastName": "自动化",
            "address": "测试地址",
            "city": "测试城市",
            "telephone": "1234567890"
        }
        
        response = requests.post(
            f"{BASE_URL}/owners",
            json=new_owner,
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 201 or response.status_code == 200
        print(f"✓ POST /owners 成功，创建主人: {new_owner['firstName']} {new_owner['lastName']}")
        
        # 返回创建的主人的ID，可用于后续测试
        return response.json().get("id", 0)
    
    def test_search_owner(self):
        """测试搜索主人"""
        # 先创建一个用于搜索的主人
        test_owner = {
            "firstName": "Search",
            "lastName": "Test",
            "address": "搜索测试",
            "city": "北京",
            "telephone": "1111111111"
        }
        
        requests.post(f"{BASE_URL}/owners", json=test_owner)
        
        # 搜索这个主人
        response = requests.get(f"{BASE_URL}/owners?lastName={test_owner['lastName']}")
        assert response.status_code == 200
        owners = response.json()
        assert len(owners) > 0
        print(f"✓ 搜索姓氏为'{test_owner['lastName']}'的主人，找到 {len(owners)} 条记录")

if __name__ == "__main__":
    tester = TestOwnerAPI()
    
    print("开始执行接口自动化测试...")
    print("=" * 50)
    
    try:
        tester.test_get_all_owners()
        owner_id = tester.test_create_owner()
        tester.test_search_owner()
        
        print("=" * 50)
        print("所有接口测试通过！")
    except AssertionError as e:
        print(f"✗ 测试失败: {e}")
    except Exception as e:
        print(f"✗ 发生异常: {e}")