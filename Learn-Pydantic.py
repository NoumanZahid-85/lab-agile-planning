from pydantic import BaseModel
# Pydantic is used for data validation of data before it is stored in the database
class Soldier(BaseModel):
    name: str
    age: int
    rank: str
    
soldier_1 = {"name": "Nouman", "age": 23, "rank": "Captain"}

soldier_data = Soldier(**soldier_1)

def add_soldier(soldier_data: Soldier):
    print(soldier_data.name)
    print(soldier_data.age)
    print(soldier_data.rank)

add_soldier(soldier_data)