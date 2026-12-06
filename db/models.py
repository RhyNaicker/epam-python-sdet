from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class OrderRecord(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_name = Column(String, nullable=False)
    item_name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    status = Column(String, default='CONFIRMED'
)

engine = create_engine('sqlite:///orders.db')
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)
