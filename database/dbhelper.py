import pymysql
from utils.logger import get_logger

logger = get_logger(__name__)

class dbhelper:

    def __init__(self,host='localhost',user='root',password='test123',database='mydb'):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def execute_query(self,query,params):
        connection = pymysql.Connection(host=self.host,user=self.user,password=self.password,database=self.database)
        cursor = connection.cursor()
        logger.info(f"{query} and {params}")
        cursor.execute(query,params)
        results = cursor.fetchall()
        logger.info(f"results : {results}")
        connection.commit()
        connection.close()
        return results
