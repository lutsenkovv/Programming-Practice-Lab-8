import sqlite3
from dataclasses import dataclass

@dataclass
class Block:
    id: int
    view: int
    desc: str
    img: bytes

    def insert(self, cur):
        #Зберігає об'єкт у базу даних
        cur.execute("INSERT INTO BLOCKS VALUES (?, ?, ?, ?)",
                    (self.id, self.view, self.desc, self.img))

    @classmethod
    def get_all(cls, cur):
        #Дістає всі блоки з бази 
        cur.execute("SELECT id, view, desc, img FROM BLOCKS")
        return [cls(*row) for row in cur.fetchall()]
   
@dataclass
class Vote:
    block_id: str
    voter_id: int
    timestamp: str
    source_id: int

    def insert(self, cur):
        cur.execute("INSERT INTO VOTES VALUES (?, ?, ?, ?)",
                    (self.block_id, self.voter_id, self.timestamp, self.source_id))

    @classmethod
    def get_all(cls, cur):
        cur.execute("SELECT block_id, voter_id, timestamp, source_id FROM VOTES")
        return [cls(*row) for row in cur.fetchall()]

@dataclass
class Person:
    id: int
    name: str
    addr: str

    def insert(self, cur):
        cur.execute("INSERT INTO PERSONS VALUES (?, ?, ?)",
                    (self.id, self.name, self.addr))

    @classmethod
    def get_all(cls, cur):
        cur.execute("SELECT id, name, addr FROM PERSONS")
        return [cls(*row) for row in cur.fetchall()]
 
@dataclass
class Source:
    id: int
    ip_addr: str
    country_code: str

    def insert(self, cur):
        cur.execute("INSERT INTO SOURCES VALUES (?, ?, ?)",
                    (self.id, self.ip_addr, self.country_code))

    @classmethod
    def get_all(cls, cur):
        cur.execute("SELECT id, ip_addr, country_code FROM SOURCES")
        return [cls(*row) for row in cur.fetchall()]

con = sqlite3.connect("data.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS BLOCKS(
    id INTEGER,
    view INTEGER,
    desc TEXT,
    img BLOB
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS PERSONS(
    id INTEGER,
    name TEXT,
    addr TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS SOURCES(
    id INTEGER,
    ip_addr TEXT,
    country_code TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS VOTES(
    block_id TEXT,
    voter_id INTEGER,
    timestamp DATETIME,
    source_id INTEGER
)
""")

# Створення об'єктів та запис їх у базу (INSERT)
b1 = Block(id=1, view=10, desc='First block', img=None)
b1.insert(cur)

p1 = Person(id=1, name='Alice', addr='Kyiv')
p1.insert(cur)

s1 = Source(id=1, ip_addr='192.168.0.1', country_code='UA')
s1.insert(cur)

v1 = Vote(block_id='abc123', voter_id=1, timestamp='2026-03-16 10:00:00', source_id=1)
v1.insert(cur)

con.commit()

#Читання з бази та вивід (Використовуємо @classmethod)
'''print("\nВсі Блоки")
all_blocks = Block.get_all(cur)
for b in all_blocks:
    print(f"Block: {b.id}, Views: {b.view}, Desc: {b.desc}")

print("\nВсі Особи")
all_persons = Person.get_all(cur)
for p in all_persons:
    print(f"Person: {p.id}, Name: {p.name}, City: {p.addr}")

print("\nДжерела")
all_sources = Source.get_all(cur)
for s in all_sources:
    print(f"Source: {s.id}, IP: {s.ip_addr}, Country: {s.country_code}")

print("\nГолоси")
all_votes = Vote.get_all(cur)
for v in all_votes:
    print(f"Vote for block: {v.block_id}, Voter ID: {v.voter_id}, Time: {v.timestamp}")

con.close()'''