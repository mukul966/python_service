from repositories.user_repo import UserRepository

class UserService:

    @staticmethod
    async def create_user(db, user_data):
        return await UserRepository.create_user(db, user_data)

    @staticmethod
    async def get_users(db):
        return await UserRepository.get_users(db)