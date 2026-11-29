from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AuthenticationError, ResourceNotFoundError
from app.core.security import create_access_token, hash_password, verify_password
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginRequest, TokenResponse
from app.models.user import UserRole
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.services.audit_service import AuditService


class AuthService:
    def __init__(self, session: AsyncSession) -> None:
        self.users = UserRepository(session)
        self.audit = AuditService(session)

    async def register_user(self, payload: UserCreate) -> UserRead:
        existing = await self.users.get_by_email(payload.email)
        if existing is not None:
            raise ValueError("A user with this email already exists.")
        user = await self.users.create(
            email=payload.email,
            full_name=payload.full_name,
            hashed_password=hash_password(payload.password),
            role=UserRole.ANALYST,
        )
        return UserRead.model_validate(user)

    async def login(self, payload: LoginRequest) -> TokenResponse:
        user = await self.users.get_by_email(payload.email)
        if user is None or not verify_password(payload.password, user.hashed_password):
            raise AuthenticationError("Invalid email or password.")
        if not user.is_active:
            raise AuthenticationError("This account is inactive.")
        token = create_access_token(str(user.id), {"role": user.role.value, "email": user.email})
        return TokenResponse(access_token=token)

    async def create_bootstrap_admin(self, *, email: str, full_name: str, password: str) -> UserRead | None:
        existing = await self.users.get_by_email(email)
        if existing is not None:
            return None
        user = await self.users.create(
            email=email,
            full_name=full_name,
            hashed_password=hash_password(password),
            role=UserRole.ADMIN,
        )
        return UserRead.model_validate(user)

    async def list_users(self) -> list[UserRead]:
        users, _ = await self.users.list(limit=500, offset=0)
        return [UserRead.model_validate(user) for user in users]

    async def update_user(self, user_id, payload: UserUpdate, *, actor_id: str | None) -> UserRead:
        user = await self.users.get(user_id)
        if user is None:
            raise ResourceNotFoundError("User was not found.")
        update_data = payload.model_dump(exclude_unset=True, mode="json")
        if actor_id == str(user.id) and (
            update_data.get("role") == UserRole.ADMIN or update_data.get("is_active") is False
        ):
            raise ValueError("Administrators cannot change their own administrator role or deactivate themselves.")
        user = await self.users.update(user, **update_data)
        await self.audit.record(
            actor_id=actor_id,
            action="user.updated",
            resource_type="user",
            resource_id=str(user.id),
            details=update_data,
        )
        return UserRead.model_validate(user)
