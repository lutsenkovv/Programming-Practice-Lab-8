import pytest
from pydantic import ValidationError
from validation import Block, Sources, Votes, Persons

#для Block
def test_block_valid():
    block = Block(id="abcdef12", view=100, desc="test", img=b"")
    assert block.id == "abcdef12"
    assert block.view == 100

def test_block_invalid_view():
    with pytest.raises(ValidationError):
        Block(id="abcdef12", view=-100, desc="test", img=b"")

def test_block_invalid_id_pattern():
    with pytest.raises(ValidationError):
        Block(id="fakeid", view=100, desc="test", img=b"")


#для Sources
def test_sources_valid():
    # Перевіряємо, що валідна IP та код країни працюють
    source = Sources(id=1, ip_addr="192.168.1.1", country_code="UA")
    assert source.id == 1
    # Pydantic може перетворювати рядок в об'єкт IP, тому перевіряємо як рядок через str()
    assert str(source.ip_addr) == "192.168.1.1" 

def test_source_invalid_ip():
    with pytest.raises(ValidationError):
        # Тепер це точно впаде, бо 999 — це невалідний октет для IP
        Sources(id=1, ip_addr="999.999.999.999", country_code="UA") 


def test_source_invalid_country_code():
    with pytest.raises(ValidationError):
        Sources(id=1, ip_addr="1.1.1.1", country_code="Ukraine")


#для Persons
def test_persons_valid():
    person = Persons(id=1, name="John", addr="Lviv")
    assert person.name == "John"

def test_person_short_name():
    with pytest.raises(ValidationError):
        Persons(id=1, name="A", addr="Lviv")

#для Votes
def test_votes_valid():
    vote = Votes(block_id="abcdef12", voter_id=1, timestamp="12-04-2026", source_id=1)
    assert vote.voter_id == 1

def test_votes_invalid_sourceid():
    with pytest.raises(ValidationError):
        Votes(block_id="abcdef12", voter_id=1, timestamp="12-04-2026", source_id=0)