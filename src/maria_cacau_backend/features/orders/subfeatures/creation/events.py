"""Eventos de observabilidade do cadastro de pedido. Nenhum leva dado do cliente."""

from enum import Enum


class CreationEvent(Enum):
    ORDER_PENDING = "ORDER_PENDING"  # extra: order=, code=
    PENDING_SAVE_FAILED = "PENDING_SAVE_FAILED"  # extra: order=, error=
    PENDING_DELETE_FAILED = "PENDING_DELETE_FAILED"  # extra: order=, error=
    PENDING_CORRUPTED = "PENDING_CORRUPTED"  # extra: order=
