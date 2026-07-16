from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.department_repository import DepartmentRepository
from app.schemas.department import (
    DepartmentCreate,
    DepartmentResponse,
    # DepartmentListResponse
)


class DepartmentService:
    def __init__(self, session: AsyncSession):
        self.rep_dep = DepartmentRepository(session)

    async def create_department(
        self,
        department_data: DepartmentCreate
    ) -> DepartmentResponse:
        department = await self.rep_dep.create_department(department_data)
        return DepartmentResponse.model_validate(department)

    async def get_all_departments(
        self,
        limit: int = 10
    ) -> list[DepartmentResponse]:
        departments = await self.rep_dep.get_all_department(limit)
        return [DepartmentResponse.model_validate(dep) for dep in departments]
