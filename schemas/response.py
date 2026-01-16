from pydantic import BaseModel, Field
from typing import Any, Optional

class APIResponse(BaseModel):
    success: bool = Field(..., description="Indicates if the operation was successful")
    message: str = Field(..., description="Response message")
    data: Optional[Any] = Field(None, description="Response data")
    errors: Optional[Any] = Field(None, description="Error details, if any")

    class ConfigDict:
        exclude_none = True