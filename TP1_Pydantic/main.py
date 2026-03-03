from pydantic import BaseModel, Field


class Accessoire(BaseModel):
    nom: str = Field(min_length=1)
    prix: float = Field(gt=0)


if __name__ == "__main__":
    accessoire = Accessoire(nom="Casque", prix=99.9)
    print(accessoire.model_dump())
