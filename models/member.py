from pydantic import BaseModel


class Member(BaseModel):
    """
    Represents the data structure of a Venue.
    """

    Name: str
    Type: str
    SurgeriesPerformed: list
    Locations:list
