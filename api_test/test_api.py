import requests
from database.dbhelper import  dbhelper

baseUrl = "https://jsonplaceholder.typicode.com"
def test_get():
    # db.execute_query("update users set job='senior qa engineer' where id=%s",(user_id,))
    # result = db.execute_query("select job from users where id=%s",(user_id,))
    # assert result[0][0] == "senior qa engineer"
    response = requests.get(baseUrl+"/users/1")
    print(f"response_time : {response.elapsed.total_seconds()}")
    assert response.status_code == 200
    data = response.json()
    print(data)
    db = dbhelper()
    # query = "insert into users(id,name,job) values (%s,%s,%s)"
    #res = db.execute_query(query,('321','bunny','qa lead'))
    #print(res)
    res = db.execute_query('select name from users where id=%s',('321',))
    print(f"res: {res[0][0]}")
    assert res[0][0] == 'bunny'


