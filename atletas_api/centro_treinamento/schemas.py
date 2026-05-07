from typing import Annotated

from pydantic import Field
from atletas_api.generics.schemas import BaseSchema

class Categoria(BaseSchema):
    nome: Annotated[str,Field(description='Nome do centro de treinamento', exemple='CT Alvorada', max_length=20)]
    endereco: Annotated[str,Field(description='Endereço do centro de treinamento', exemple='Rua tal, q02', max_length=60)]
    proprietario: Annotated[str,Field(description='Proprietario do centro de treinamento', exemple='Ramon Rodriges', max_length=30)]