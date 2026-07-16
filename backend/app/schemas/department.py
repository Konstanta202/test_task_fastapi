from pydantic import BaseModel, ConfigDict


class DepartmentCreate(BaseModel):
    name: str


class DepartmentResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


class DepartmentListResponse(BaseModel):
    departments: list[DepartmentResponse]
    toral: int

    model_config = ConfigDict(from_attributes=True)
