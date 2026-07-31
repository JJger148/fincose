"""Security and authorization module."""

from datetime import datetime, timedelta
from enum import Enum
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class Role(str, Enum):
    """System roles."""

    CFO = "cfo"
    CONTROLLER = "controller"
    ACCOUNTING_MANAGER = "accounting_manager"
    ACCOUNTANT = "accountant"
    AUDITOR = "auditor"
    AI_AGENT = "ai_agent"


class Permission(str, Enum):
    """System permissions."""

    READ_GL = "read:gl"
    WRITE_GL = "write:gl"
    PREPARE_RECONCILIATION = "prepare:reconciliation"
    APPROVE_RECONCILIATION = "approve:reconciliation"
    PREPARE_JOURNAL = "prepare:journal"
    APPROVE_JOURNAL = "approve:journal"
    VIEW_REPORTS = "view:reports"
    MANAGE_USERS = "manage:users"
    MANAGE_POLICIES = "manage:policies"
    VIEW_AUDIT = "view:audit"
    EXECUTE_AGENT = "execute:agent"
    APPROVE_AGENT = "approve:agent"


ROLE_PERMISSIONS: dict[Role, set[Permission]] = {
    Role.CFO: {
        Permission.READ_GL,
        Permission.WRITE_GL,
        Permission.PREPARE_RECONCILIATION,
        Permission.APPROVE_RECONCILIATION,
        Permission.PREPARE_JOURNAL,
        Permission.APPROVE_JOURNAL,
        Permission.VIEW_REPORTS,
        Permission.MANAGE_USERS,
        Permission.MANAGE_POLICIES,
        Permission.VIEW_AUDIT,
        Permission.EXECUTE_AGENT,
        Permission.APPROVE_AGENT,
    },
    Role.CONTROLLER: {
        Permission.READ_GL,
        Permission.WRITE_GL,
        Permission.PREPARE_RECONCILIATION,
        Permission.APPROVE_RECONCILIATION,
        Permission.PREPARE_JOURNAL,
        Permission.APPROVE_JOURNAL,
        Permission.VIEW_REPORTS,
        Permission.VIEW_AUDIT,
        Permission.EXECUTE_AGENT,
        Permission.APPROVE_AGENT,
    },
    Role.ACCOUNTING_MANAGER: {
        Permission.READ_GL,
        Permission.PREPARE_RECONCILIATION,
        Permission.APPROVE_RECONCILIATION,
        Permission.PREPARE_JOURNAL,
        Permission.APPROVE_JOURNAL,
        Permission.VIEW_REPORTS,
        Permission.EXECUTE_AGENT,
    },
    Role.ACCOUNTANT: {
        Permission.READ_GL,
        Permission.PREPARE_RECONCILIATION,
        Permission.PREPARE_JOURNAL,
        Permission.VIEW_REPORTS,
    },
    Role.AUDITOR: {
        Permission.READ_GL,
        Permission.VIEW_REPORTS,
        Permission.VIEW_AUDIT,
    },
    Role.AI_AGENT: {
        Permission.READ_GL,
        Permission.PREPARE_RECONCILIATION,
        Permission.PREPARE_JOURNAL,
        Permission.VIEW_REPORTS,
        Permission.EXECUTE_AGENT,
    },
}


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash a password."""
    return pwd_context.hash(password)


def create_access_token(data: dict[str, Any], expires_delta: timedelta | None = None) -> str:
    """Create a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def decode_token(token: str) -> dict[str, Any] | None:
    """Decode and verify a JWT token."""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        return payload
    except JWTError:
        return None


def check_permission(role: Role, permission: Permission) -> bool:
    """Check if a role has a specific permission."""
    return permission in ROLE_PERMISSIONS.get(role, set())


class AgentPermissions:
    """Restricted permissions for AI agents."""

    ALLOWED = {
        Permission.READ_GL,
        Permission.PREPARE_RECONCILIATION,
        Permission.PREPARE_JOURNAL,
        Permission.VIEW_REPORTS,
        Permission.EXECUTE_AGENT,
    }

    DENIED = {
        Permission.WRITE_GL,
        Permission.APPROVE_RECONCILIATION,
        Permission.APPROVE_JOURNAL,
        Permission.APPROVE_AGENT,
        Permission.MANAGE_USERS,
        Permission.MANAGE_POLICIES,
    }

    @classmethod
    def can_execute(cls, permission: Permission) -> bool:
        """Check if agent can execute this permission."""
        return permission in cls.ALLOWED

    @classmethod
    def is_restricted(cls, permission: Permission) -> bool:
        """Check if this permission is denied for agents."""
        return permission in cls.DENIED
