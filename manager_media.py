import sqlite3

import sqlite3 as sql

def connect_bd_1(path):
    conn = sql.connect(path)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables_1(path):
    conn_bd = connect_bd_1(path)
    conn_bd.execute("""
    CREATE TABLE IF NOT EXISTS lessons (
    id integer primary key,
    title varchar(255) not null,
    media_url  varchar(255) not null
    );
    """)
    conn_bd.commit()
    conn_bd.close()

def insert_values_1(path):
    conn_bd = connect_bd_1(path)
    conn_bd.execute("""delete from lessons;""")
    conn_bd.execute("""insert into lessons values (1, 'ЛАДЬЯ', 'https://www.youtube.com/embed/YWy0OpX-eJk')""")
    conn_bd.execute("""insert into lessons values (2, 'ПЕШКА', 'https://www.youtube.com/embed/yx2zsEacVC8')""")
    conn_bd.execute("""insert into lessons values (3, 'КОНЬ', 'https://www.youtube.com/embed/cKu-H7e7c6s')""")
    conn_bd.execute("""insert into lessons values (4, 'СЛОН', 'https://www.youtube.com/embed/PV2PdeZMCvo')""")
    conn_bd.execute("""insert into lessons values (5, 'ФЕРЗЬ (КОРОЛЕВА)','https://www.youtube.com/embed/IMI6HzYIjEg')""")
    conn_bd.execute("""insert into lessons values (6, 'КОРОЛЬ', 'https://www.youtube.com/embed/eoJyaAgx4KQ')""")
    conn_bd.execute("""insert into lessons values (7, 'МАНЭКИ-НЭКО', 'https://www.youtube.com/embed/PqUTqXOrm3I')""")
    conn_bd.execute("""insert into lessons values (8, 'ЖЕЛУДЬ', 'https://www.youtube.com/embed/ugUTqvYnPj4')""")
    conn_bd.execute("""insert into lessons values (9, 'СНЕЖИНКА', 'https://www.youtube.com/embed/i7mPfvDQuAQ')""")
    conn_bd.execute("""insert into lessons values (10, 'ТОТОРО', 'https://www.youtube.com/embed/30k2t2e6DSo')""")
    conn_bd.commit()
    conn_bd.close()

def all_lessons(path):
    conn_bd = connect_bd_1(path)
    cur = conn_bd.cursor()
    req_sql = """
    SELECT 
    *
    FROM lessons;
    """
    try:
        cur.execute(req_sql)
        result = cur.fetchall()
        conn_bd.close()
        if result:
            return result
    except:
        print('Ошибка чтения видео.')
        conn_bd.close()
    return []