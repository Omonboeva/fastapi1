from sqlalchemy import ForeignKey, Column, String, Integer, Numeric, \
    Boolean, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy_utils import Choice
from database import Base


class Users(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    first_name = Column(String(20))
    last_name = Column(String(20))
    email = Column(String(20))
    user_active = Column(Boolean=False)
    user_name = Column(String(30))
    password = Column(Integer(4))
    is_active = Column(Boolean=False)
    created_date = Column(DateTime, default=datetime.now())

    products = relationship('Products', back_populates='users')
    orders = relationship('Orders', back_populates='users')
    category = relationship('Category', back_populates='users')

