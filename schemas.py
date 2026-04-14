from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    auth_provider: Optional[str]=None
    google_id: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    auth_provider: Optional[str]=None
    google_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Sessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PasswordResetTokens(BaseModel):
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at_dt: Optional[Any]=None
    is_used: Optional[Union[int, float]]=None


class ReadPasswordResetTokens(BaseModel):
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at_dt: Optional[Any]=None
    is_used: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    token: Optional[str]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPasswordResetTokens(BaseModel):
    user_id: Optional[int]=None
    token: Optional[str]=None
    expires_at_dt: Optional[str]=None
    is_used: Optional[int]=None

    class Config:
        from_attributes = True



class PutPasswordResetTokensId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    token: Optional[str]=None
    expires_at_dt: Optional[str]=None
    is_used: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    auth_provider: Optional[str]=None
    google_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    auth_provider: Optional[str]=None
    google_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    google_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPasswordResetTokensIdQueryParams(BaseModel):
    """Query parameter validation for get_password_reset_tokens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePasswordResetTokensIdQueryParams(BaseModel):
    """Query parameter validation for delete_password_reset_tokens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
