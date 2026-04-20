from sqlalchemy.future import select
from models.user_model import User

class UserRepository:

    @staticmethod
    async def create_user(db, user_data):
        user = User(**user_data.dict())
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    @staticmethod
    async def get_users(db):
        result = await db.execute(select(User))
        return result.scalars().all()

    @staticmethod
    async def get_user_by_id(db, user_id):
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()