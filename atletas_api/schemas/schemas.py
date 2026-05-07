from typing import Annotated
from pydantic import  Field, PositiveFloat

from atletas_api.generics.schemas import BaseSchema
class Atleta(BaseSchema):
    nome:  Annotated[str,Field(description='Nome do atleta', exemple='João Silva', max_length=50)]
    idade: Annotated[int,Field(description='Idade do atleta', exemple=25)]
    cpf:  Annotated[str,Field(description='cpf do atleta', exemple='12345678900', max_length=11)]
    peso: Annotated[PositiveFloat,Field(description='peso do atleta', exemple=75.5)]
    altura: Annotated[PositiveFloat,Field(description='altura do atleta', exemple=1.80)]
    genero: Annotated[str,Field(description='gênero do atleta', exemple='M/F', max_length=1)]
    