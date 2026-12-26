from pydantic import BaseModel,Field
from typing import Optional,List
## Pydantic is used for validation.Implemented in RUST
class Person(BaseModel):
    name:str
    age:int
    city:str
    #optional[Type] indicates fields can be None
    salary: Optional[float] = None
    Address: Optional[List[str]] = None



person = Person(name = "Akshay",age=34,city = "Noida",Address=["Noida","BGS","PAT"])
print(person)

class Item(BaseModel):
    name:str=Field(min_length=2,max_length=10)
    age:int= Field(max_digits=2,gt=10,lt=60)


print(Item.model_json_schema())   