from pydantic import BaseModel, Field, IPvAnyAddress # Додали вбудовану валідацію IP

class Block(BaseModel):
    id: str = Field(pattern=r"^[0-9a-fA-F]{8}$")# ID має складатися рівно з 8 символів, і це мають бути шістнадцяткові цифри (від 0 до 9, або літери від A до F).
    view: int = Field(ge=0)
    desc: str = Field(min_length=1)# гарантує, що опис не буде порожнім рядком
    img: bytes

class Votes(BaseModel):
    block_id: str = Field(pattern=r"^[0-9a-fA-F]{8}$")# ID блоку має складатися рівно з 8 символів, і це мають бути шістнадцяткові цифри (від 0 до 9, або літери від A до F).
    voter_id: int = Field(gt=0)
    timestamp: str  
    source_id: int = Field(gt=0)

class Persons(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=2)
    addr: str = Field(min_length=1) 

class Sources(BaseModel):
    id: int = Field(gt=0)
    ip_addr: IPvAnyAddress 
    country_code: str = Field(pattern=r"^[A-Z]{2}$")