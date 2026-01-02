from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    group_id: Optional[int]=None
    is_group_admin: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    group_id: Optional[int]=None
    is_group_admin: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Groups(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    invite_code: Optional[str]=None
    admin_user_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadGroups(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    invite_code: Optional[str]=None
    admin_user_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount_paise: Optional[int]=None
    category: Optional[str]=None
    expense_date_dt: Optional[datetime.date]=None


class ReadExpenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount_paise: Optional[int]=None
    category: Optional[str]=None
    expense_date_dt: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GroupNotes(BaseModel):
    group_id: Optional[int]=None
    content: Optional[str]=None
    updated_at_dt: Optional[Any]=None


class ReadGroupNotes(BaseModel):
    group_id: Optional[int]=None
    content: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostReminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGroups(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    invite_code: Optional[str]=None
    admin_user_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    type: Optional[str]=None
    invite_code: Optional[str]=None
    admin_user_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    group_id: Optional[int]=None
    is_group_admin: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    group_id: Optional[int]=None
    is_group_admin: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount_paise: Optional[int]=None
    category: Optional[str]=None
    expense_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PutExpensesId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount_paise: Optional[int]=None
    category: Optional[str]=None
    expense_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PutGroupNotesId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    content: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGroupNotes(BaseModel):
    group_id: Optional[int]=None
    content: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetGroupsIdQueryParams(BaseModel):
    """Query parameter validation for get_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroupsIdQueryParams(BaseModel):
    """Query parameter validation for delete_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroupNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_group_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroupNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_group_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
