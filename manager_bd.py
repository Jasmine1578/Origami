import sqlite3

import sqlite3 as sql

def connect_bd(path):
    conn = sql.connect(path)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables(path):
    conn_bd = connect_bd(path)
    conn_bd.execute("""
    CREATE TABLE IF NOT EXISTS product (
    id integer primary key,
    title varchar(255) not null,
    description varchar(255) not null,
    image_url  varchar(255) not null
    );
    """)
    conn_bd.commit()
    conn_bd.close()

def insert_values(path):
    conn_bd = connect_bd(path)
    conn_bd.execute("""delete from product;""")
    conn_bd.execute("""insert into product values (1, 'ЛАДЬЯ', 
    'Описание: шахматная фигура, представляющая собой башню. Ладья может двигаться на любое
     число полей по горизонтали или по вертикали при условии, что на её пути нет фигур.', 'images/1.jpg')""")
    conn_bd.execute("""insert into product values (2, 'ПЕШКА', 
        'Описание: самая слабая, но смелая шахматная фигура. 
        Пешка ходит вперед на одну клетку, но из своей начальной позиции она имеет право 
        сделать первым ходом прыжок через одно поле.', 'images/2.jpg')""")
    conn_bd.execute("""insert into product values (3, 'КОНЬ', 
         'Описание:  шахматная фигура, представленная головой и шеей лошади. 
         Конь ходит буквой Г и может перепрыгивать как через свои, так и через чужие шахматные фигуры.', 'images/3.jpg')""")
    conn_bd.execute("""insert into product values (4, 'СЛОН', 
         'Описание: шахматная фигура, которая может ходить на любое расстояние, но только по диагоналям. 
         До конца игры слон не меняет своего цвета.', 'images/4.jpg')""")
    conn_bd.execute("""insert into product values (5, 'ФЕРЗЬ (КОРОЛЕВА)', 
          'Описание: самая сильная шахматная фигура. Ферзь может ходить по прямой в любом направлении, 
          но при этом он не может перепрыгивать через другие фигуры.', 'images/5.jpg')""")
    conn_bd.execute("""insert into product values (6, 'КОРОЛЬ', 
          'Описание: самая главная шахматная фигура. Именно от короля зависит результат партии: 
          выигрывает тот, кто первый загонит короля соперника в ловушку и объявит ему мат.', 'images/6.jpg')""")
    conn_bd.execute("""insert into product values (7, 'МАНЭКИ-НЭКО', 
          'Описание: широко распространённая японская фигурка, часто сделанная из фарфора
           или керамики, которая, как полагают, приносит её владельцу удачу.', 'images/7.jpg')""")
    conn_bd.execute("""insert into product values (8, 'ЖЕЛУДЬ', 
           'Описание: легендарный предмет из серии полнометражных фильмов "Ледниковый период". Саблезубая белка Скрэт 
           на протяжении всех историй гонится за своим желудем, и, как только ей удается его поймать, 
           она обычно обнимает его или делает вид, что ест, но это счастье, к сожалению, длится недолго,
            так как она всегда его теряет.', 'images/8.jpg')""")
    conn_bd.execute("""insert into product values (9, 'СНЕЖИНКА', 
           'Описание: отдельный ледяной кристалл, выпадающий из облаков в виде атмосферных осадков.
           Современная международная классификация форм ледяных кристаллов выделяет более 40 основных типов снежинок. 
           Наиболее часто встречающимися формами снежинок являются дендриты — звёзды с шестилучевой симметрией в основе.', 
           'images/9.jpg')""")
    conn_bd.execute("""insert into product values (10, 'ТОТОРО', 
           'Описание: хранитель леса из аниме-фильма "Мой сосед Тоторо". Хотя он и изображён добрым и милым, но
           в фильме присутствуют намёки на то, что злить его не стоит, а то может случиться беда. Большого Тоторо 
           (серого цвета), рост которого более двух метров, почти всегда сопровождают его маленькие спутники: синий — Средний Тоторо —
           и белый — Маленький Тоторо.', 'images/10.jpg')""")
    conn_bd.commit()
    conn_bd.close()

def all_products(path):
    conn_bd = connect_bd(path)
    cur = conn_bd.cursor()
    req_sql = """
    SELECT 
    *
    FROM product;
    """
    try:
        cur.execute(req_sql)
        result = cur.fetchall()
        conn_bd.close()
        if result:
            return result
    except:
        print('Ошибка чтения БД.')
        conn_bd.close()
    return []