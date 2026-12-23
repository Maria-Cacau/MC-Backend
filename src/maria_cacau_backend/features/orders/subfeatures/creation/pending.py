"""Pedidos com número reservado que ainda não entraram na fonte de dados: um JSON por pedido."""

import json
import os
import tempfile
from pathlib import Path

from ....._runtime import Environment, runtime
from .events import CreationEvent


def _path(number: str) -> Path:
    directory = runtime.storage_dir or (
        Path.home() / ".mariacacau" / "backend" / "pending-orders"
    )
    return directory / f"{number}.json"


def _write(path: Path, body: dict) -> None:
    """Grava num temporário e troca de nome, para uma queda nunca deixar o arquivo pela metade. Só o
    dono lê: o conteúdo tem dado de cliente."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.parent.chmod(0o700)
    handle, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")  # nasce 600
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as file:
            json.dump(body, file)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


class PendingOrders:
    """No ambiente de teste, ou quando o disco falha, o pendente fica só em memória.

    O `number` vira nome de arquivo: quem chama só passa números já validados.
    """

    def __init__(self) -> None:
        self._memory: dict[str, dict] = {}

    def save(self, number: str, body: dict) -> None:
        if runtime.environment is Environment.TEST:
            self._memory[number] = body
            return
        try:
            _write(_path(number), body)
            self._memory.pop(number, None)
        except OSError as error:
            self._memory[number] = body
            runtime.observer.log(
                CreationEvent.PENDING_SAVE_FAILED,
                order=number,
                error=type(error).__name__,
            )

    def load(self, number: str) -> dict | None:
        if number in self._memory or runtime.environment is Environment.TEST:
            return self._memory.get(number)
        try:
            body = json.loads(_path(number).read_text(encoding="utf-8"))
        except FileNotFoundError:
            return None
        except (OSError, ValueError):
            body = None
        if not isinstance(body, dict):
            runtime.observer.log(CreationEvent.PENDING_CORRUPTED, order=number)
            return None
        return body

    def delete(self, number: str) -> None:
        self._memory.pop(number, None)
        if runtime.environment is Environment.TEST:
            return
        try:
            _path(number).unlink(missing_ok=True)
        except OSError as error:
            runtime.observer.log(
                CreationEvent.PENDING_DELETE_FAILED,
                order=number,
                error=type(error).__name__,
            )
