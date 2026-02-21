from abc import ABC, abstractmethod
from typing import List
from app.domain.models.product import Product

class ProductRepository(ABC):

    @abstractmethod
    def get_all(self) -> List[Product]:
        pass

    @abstractmethod
    def get_by_id(self, id: int) -> Product:
        pass

    @abstractmethod
    def create(self, product: Product):
        pass

    @abstractmethod
    def update(self, product: Product):
        pass

    @abstractmethod
    def delete(self, id: int):
        pass