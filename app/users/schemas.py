from datetime import datetime

from alembic.environment import Optional
from pydantic import BaseModel, ConfigDict, Field


class FormBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    role: str = Field(min_length=1, max_length=100)
    company: str = Field(min_length=1, max_length=100)
    mail: str = Field(min_length=1, max_length=100)
    number: str = Field(min_length=10, max_length=10)
    question_id: int
    text: str = Field(min_length=1, max_length=100)
    meeting_date: Optional[datetime] = None



class FormRequest(FormBase):
    pass
    

class FormResponse(FormBase):
    model_config = ConfigDict(from_attributes=True)
    id_form: int
    date_created: datetime