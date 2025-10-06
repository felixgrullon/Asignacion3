from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    description = Column(String(120), nullable=False)

    def __repr__(self):
        #return f"<Product(id={self.id}, name='{self.name}', description='{self.description}')>"
        return f"<Product: id={self.id:3} | name={self.name:25} | description={self.description}>"