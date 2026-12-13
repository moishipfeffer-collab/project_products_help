from pydantic import BaseModel,Field
class ProductCreate(BaseModel):
    name:str = Field(min_length=2,max_length=100)
    description: str = Field(min_length=1,max_length=255)
    price:float = Field(gt=0)
    quantity:int = Field(ge=0)
    category:str = Field(min_length=1,max_length=50)

class ProductUpdate(BaseModel):
    name:str = Field(default=None,min_length=2,max_length=100)
    description: str = Field(default=None,min_length=1,max_length=255)
    price:float = Field(default=None,gt=0)
    quantity:int = Field(default=None,ge=0)
    category:str = Field(default=None,min_length=1,max_length=50)

