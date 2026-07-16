from sqlalchemy.ext.asyncio import AsyncSession
from app.models.department import Department
from app.schemas.department import DepartmentCreate
from sqlalchemy import select


class DepartmentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_department(
        self,
        departmet_data: DepartmentCreate
    ) -> Department:
        department = Department(**departmet_data.model_dump())
        self.session.add(department)
        await self.session.commit()
        await self.session.refresh(department)
        return department

    async def get_all_department(
        self,
        limit: int = 10
    ) -> list[Department]:
        query = select(Department).limit(limit)
        result = await self.session.execute(query)
        return list(result.scalars().all())
