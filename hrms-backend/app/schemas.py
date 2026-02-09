from pydantic import BaseModel, ConfigDict
from datetime import date

class EmployeeBase(BaseModel):
    name: str
    email: str
    position: str

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int

    # Updated for Pydantic V2
    model_config = ConfigDict(from_attributes=True)


class AttendanceBase(BaseModel):
    employee_id: int
    date: date
    status: str

class AttendanceCreate(AttendanceBase):
    pass

class Attendance(AttendanceBase):
    id: int

    # Updated for Pydantic V2
    model_config = ConfigDict(from_attributes=True)