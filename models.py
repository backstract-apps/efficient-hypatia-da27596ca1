from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    group_id = Column(Integer, primary_key=False )
    is_group_admin = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Groups(Base):
    __tablename__ = 'groups'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    type = Column(String, primary_key=False )
    invite_code = Column(String, primary_key=False )
    admin_user_id = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Expenses(Base):
    __tablename__ = 'expenses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    group_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    amount_paise = Column(Integer, primary_key=False )
    category = Column(String, primary_key=False )
    expense_date_dt = Column(Date, primary_key=False )


class Reminders(Base):
    __tablename__ = 'reminders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    group_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    due_date_dt = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class GroupNotes(Base):
    __tablename__ = 'group_notes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    group_id = Column(Integer, primary_key=False )
    content = Column(String, primary_key=False )
    updated_at_dt = Column(DateTime, primary_key=False )


