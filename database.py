# pip install mysql-connector-python python-dotenv

import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def getDbConnection():
    """ MySQL 데이터베이스 연결을 생성하고 반환합니다. """
    try:
        dbConnection = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DB")
        )
        return dbConnection
    except Exception as e:
        print(f"DB 연결 실패: {str(e)}")
        return None

def initDatabase():
    """ 분석 결과를 저장할 테이블을 초기화합니다. """
    try:
        dbConnection = getDbConnection()
        if dbConnection is not None:
            dbCursor = dbConnection.cursor()
            createTableQuery = """
            CREATE TABLE IF NOT EXISTS analysis_results (
                id INT AUTO_INCREMENT PRIMARY KEY,
                fileName VARCHAR(255),
                question TEXT,
                answer TEXT,
                usedModel VARCHAR(50),
                createdAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
            dbCursor.execute(createTableQuery)
            dbConnection.commit()
            dbCursor.close()
            dbConnection.close()
    except Exception as e:
        print(f"테이블 생성 실패: {str(e)}")

def saveAnalysisResult(fileName, question, answer, usedModel):
    """ 분석 결과를 데이터베이스에 저장합니다. """
    try:
        dbConnection = getDbConnection()
        if dbConnection is not None:
            dbCursor = dbConnection.cursor()
            insertQuery = "INSERT INTO analysis_results (fileName, question, answer, usedModel) VALUES (%s, %s, %s, %s)"
            dataValues = (fileName, question, answer, usedModel)
            dbCursor.execute(insertQuery, dataValues)
            dbConnection.commit()
            dbCursor.close()
            dbConnection.close()
            return True
        return False
    except Exception as e:
        print(f"데이터 저장 실패: {str(e)}")
        return False

# 초기화 실행
if __name__ == "__main__":
    initDatabase()
