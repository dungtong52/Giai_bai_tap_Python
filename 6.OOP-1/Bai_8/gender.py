from enum import Enum

class Gender(Enum):
    MALE = 1
    FEMALE = 2
    OTHER = 3

    # Phuong thuc de lay gia tri cua enum
    @classmethod
    def get_names(cls):
        return [member.name for member in cls]