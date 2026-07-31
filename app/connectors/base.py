"""Base Connector Framework for Finance Systems."""

from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class ConnectorType(str, Enum):
    """Types of finance system connectors."""

    ERP = "erp"
    GL = "gl"
    AP = "ap"
    AR = "ar"
    PAYROLL = "payroll"
    FIXED_ASSETS = "fixed_assets"
    BANK = "bank"
    REPORTING = "reporting"


class ConnectorStatus(str, Enum):
    """Status of a connector."""

    DISCONNECTED = "disconnected"
    CONNECTED = "connected"
    ERROR = "error"
    SYNCING = "syncing"


class ConnectorConfig(BaseModel):
    """Configuration for a connector."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    connector_type: ConnectorType
    is_enabled: bool = True

    # Connection settings
    host: str | None = None
    port: int | None = None
    base_url: str | None = None
    api_key: str | None = None
    api_secret: str | None = None

    # Authentication
    auth_type: str = "api_key"  # api_key, oauth2, basic, certificate
    tenant_id: str | None = None

    # Sync settings
    sync_interval_minutes: int = 60
    last_sync: datetime | None = None

    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class BaseConnector(ABC):
    """Base class for all finance system connectors.

    Connectors provide a unified interface to access data from
    various finance systems (ERP, GL, AP, AR, etc.).
    """

    def __init__(self, config: ConnectorConfig):
        self.config = config
        self.status = ConnectorStatus.DISCONNECTED
        self._client: Any = None

    @abstractmethod
    async def connect(self) -> bool:
        """Establish connection to the finance system."""
        pass

    @abstractmethod
    async def disconnect(self) -> bool:
        """Disconnect from the finance system."""
        pass

    @abstractmethod
    async def test_connection(self) -> tuple[bool, str]:
        """Test the connection to the finance system."""
        pass

    @abstractmethod
    async def sync(self) -> dict[str, Any]:
        """Sync data from the finance system."""
        pass

    @property
    @abstractmethod
    def connector_type(self) -> ConnectorType:
        """Get the type of this connector."""
        pass

    def is_connected(self) -> bool:
        """Check if connector is connected."""
        return self.status == ConnectorStatus.CONNECTED


class DataTransformer:
    """Utility for transforming data between formats."""

    @staticmethod
    def transform_gl_entry(data: dict[str, Any]) -> dict[str, Any]:
        """Transform GL entry to standard format."""
        return {
            "account_id": data.get("account_number") or data.get("account_id"),
            "account_name": data.get("account_name"),
            "date": data.get("transaction_date") or data.get("posting_date"),
            "amount": data.get("amount"),
            "description": data.get("description") or data.get("memo"),
            "source": data.get("source") or data.get("transaction_type"),
            "reference": data.get("reference_id") or data.get("doc_number"),
            "department": data.get("department") or data.get("department_id"),
            "location": data.get("location"),
        }

    @staticmethod
    def transform_journal_entry(data: dict[str, Any]) -> dict[str, Any]:
        """Transform journal entry to standard format."""
        return {
            "entry_id": data.get("entry_id") or data.get("journal_id"),
            "entry_number": data.get("entry_number") or data.get("doc_number"),
            "entry_date": data.get("entry_date") or data.get("posting_date"),
            "description": data.get("description") or data.get("memo"),
            "lines": [
                DataTransformer.transform_gl_entry(line)
                for line in data.get("lines", [])
            ],
            "status": data.get("status", "pending"),
            "source_system": data.get("source_system"),
            "source_id": data.get("source_id"),
        }

    @staticmethod
    def transform_reconciliation(data: dict[str, Any]) -> dict[str, Any]:
        """Transform reconciliation data to standard format."""
        return {
            "reconciliation_id": data.get("reconciliation_id"),
            "account_id": data.get("account_id"),
            "account_name": data.get("account_name"),
            "period": data.get("period"),
            "gl_balance": data.get("gl_balance"),
            "source_balance": data.get("source_balance"),
            "variance": data.get("variance"),
            "status": data.get("status", "pending"),
            "reviewed_by": data.get("reviewed_by"),
            "review_date": data.get("review_date"),
        }
