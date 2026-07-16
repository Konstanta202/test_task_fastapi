from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.db import get_db
from app.service.department_service import DepartmentService
from app.schemas.department import (
    DepartmentCreate,
    DepartmentResponse
)

router = APIRouter(prefix="/departments", tags=["departments"])


@router.post("/")
async def create_department(
    department_data: DepartmentCreate,
    db: AsyncSession = Depends(get_db)
) -> DepartmentResponse:
    dep_service = DepartmentService(db)
    department = await dep_service.create_department(department_data)
    return department


@router.get("/all")
async def get_all_departments(
    limit: int = 10,
    db: AsyncSession = Depends(get_db)
) -> list[DepartmentResponse]:
    dep_service = DepartmentService(db)
    departments = await dep_service.get_all_departments(limit)
    return departments
