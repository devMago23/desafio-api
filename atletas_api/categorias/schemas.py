from typing import Annotated

from pydantic import Field
from atletas_api.generics.schemas import BaseSchema


class Categoria(BaseSchema):
    nome: Annotated[str,Field(description='Nome da categoria', exemple='Scale', max_length=10)]