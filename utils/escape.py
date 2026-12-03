from fastapi import Query, Depends
from sqlalchemy.ext.asyncio import AsyncSession

# 导入会话
from config.db_config import get_db_session




# 定义转义函数
def escape_like(
    kw: str = Query(..., min_length=2, max_length=10)
)->str:
    return kw.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")