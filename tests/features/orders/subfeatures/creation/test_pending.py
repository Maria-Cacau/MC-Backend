"""`PendingOrders`: um JSON por pedido em disco, ou memória.

Cenários:
- produção: arquivo `<número>.json` na pasta configurada (padrão na pasta do usuário), só para o
  dono; sobrevive a outra instância; regravar e apagar;
- ambiente de teste: só memória, o disco não é lido nem tocado;
- disco que falha na gravação: fica em memória e é registrado; o arquivo anterior não se corrompe e
  o temporário não sobra;
- arquivo ilegível conta como ausente e é registrado; falha ao apagar é registrada e não sobe.

Fora deste arquivo: quando o pendente é guardado e apagado (`test_service.py`).
"""

import json
import os
import stat
from pathlib import Path

import pytest

from maria_cacau_backend import Environment
from maria_cacau_backend._runtime import runtime
from maria_cacau_backend.features.orders.subfeatures.creation.pending import (
    PendingOrders,
)
from tests.mocks.observer import ObserverSpy

posix_only = pytest.mark.skipif(os.name == "nt", reason="permissão POSIX")


@pytest.fixture
def folder(
    observer: ObserverSpy, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Path:
    """Produção gravando numa pasta temporária. Pede o observador antes, porque configurá-lo depois
    apagaria a pasta."""
    path = tmp_path / "pending"
    monkeypatch.setattr(runtime, "environment", Environment.PROD)
    monkeypatch.setattr(runtime, "storage_dir", path)
    return path


def stored(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def logged(observer: ObserverSpy) -> list[tuple[str, dict]]:
    return [(event.value, extra) for event, extra in observer.calls]


def fail_replace(monkeypatch: pytest.MonkeyPatch, error: BaseException) -> None:
    def refuse(*args: object) -> None:
        raise error

    monkeypatch.setattr(os, "replace", refuse)


class TestPendingOrdersDisk:
    def test_one_file_per_order_read_by_a_new_instance(self, folder: Path) -> None:
        """Cada número tem o seu JSON, e outra instância o lê."""
        # Given
        pending = PendingOrders()

        # When
        pending.save("26901,0", {"source": "Açaí"})
        pending.save("26902,1", {"source": "B"})

        # Then
        assert sorted(p.name for p in folder.iterdir()) == [
            "26901,0.json",
            "26902,1.json",
        ]
        assert stored(folder / "26901,0.json") == {"source": "Açaí"}
        assert PendingOrders().load("26902,1") == {"source": "B"}

    @posix_only
    def test_only_the_owner_reads(self, folder: Path) -> None:
        """Arquivo 600 e pasta 700, mesmo que a pasta já existisse aberta."""
        # Given
        folder.mkdir()
        folder.chmod(0o755)

        # When
        PendingOrders().save("26901,0", {})

        # Then
        assert stat.S_IMODE(folder.stat().st_mode) == 0o700
        assert stat.S_IMODE((folder / "26901,0.json").stat().st_mode) == 0o600

    def test_default_folder_is_inside_the_user_home(
        self, folder: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Sem pasta configurada, grava em `~/.mariacacau/backend/pending-orders`."""
        # Given
        home = tmp_path / "home"
        monkeypatch.setattr(runtime, "storage_dir", None)
        monkeypatch.setattr(Path, "home", lambda: home)

        # When
        PendingOrders().save("26901,0", {"n": 12})

        # Then
        expected = home / ".mariacacau" / "backend" / "pending-orders"
        assert stored(expected / "26901,0.json") == {"n": 12}

    def test_delete_removes_only_that_order(self, folder: Path) -> None:
        """O outro pendente continua no disco."""
        # Given
        pending = PendingOrders()
        pending.save("26901,0", {"n": 1})
        pending.save("26902,0", {"n": 2})

        # When
        pending.delete("26901,0")

        # Then
        assert [p.name for p in folder.iterdir()] == ["26902,0.json"]
        assert pending.load("26901,0") is None

    def test_missing_order_is_silent(self, folder: Path, observer: ObserverSpy) -> None:
        """Ler ou apagar o que não existe não registra nada."""
        # Given
        pending = PendingOrders()

        # When
        result = pending.load("26901,0")
        pending.delete("26901,0")

        # Then
        assert result is None
        assert observer.calls == []

    @pytest.mark.parametrize("content", [b"{", b"", b"[12]", b'"x"', b"\xff\xfe{}"])
    def test_corrupted_file_counts_as_absent(
        self, folder: Path, observer: ObserverSpy, content: bytes
    ) -> None:
        """JSON quebrado, que não é objeto ou fora de UTF-8 é registrado."""
        # Given
        folder.mkdir()
        (folder / "26901,0.json").write_bytes(content)

        # When
        result = PendingOrders().load("26901,0")

        # Then
        assert result is None
        assert logged(observer) == [("PENDING_CORRUPTED", {"order": "26901,0"})]

    def test_unreadable_file_counts_as_absent(
        self, folder: Path, observer: ObserverSpy
    ) -> None:
        """Erro do sistema na leitura não sobe."""
        # Given
        (folder / "31044,0.json").mkdir(parents=True)

        # When
        result = PendingOrders().load("31044,0")

        # Then
        assert result is None
        assert logged(observer) == [("PENDING_CORRUPTED", {"order": "31044,0"})]

    def test_delete_failure_is_logged(
        self, folder: Path, observer: ObserverSpy, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Arquivo que não sai não interrompe o cadastro."""
        # Given
        pending = PendingOrders()
        pending.save("26901,0", {"n": 1})

        def refuse(self: Path, missing_ok: bool = False) -> None:
            raise PermissionError

        monkeypatch.setattr(Path, "unlink", refuse)

        # When
        pending.delete("26901,0")

        # Then
        assert logged(observer) == [
            ("PENDING_DELETE_FAILED", {"order": "26901,0", "error": "PermissionError"})
        ]


class TestPendingOrdersDiskFailure:
    def test_unusable_folder_falls_back_to_memory(
        self, folder: Path, observer: ObserverSpy
    ) -> None:
        """Com um arquivo no lugar da pasta, o pedido fica em memória e a falha é registrada."""
        # Given
        folder.write_text("x", encoding="utf-8")
        pending = PendingOrders()

        # When
        pending.save("26901,0", {"n": 12})

        # Then
        assert pending.load("26901,0") == {"n": 12}
        assert logged(observer) == [
            ("PENDING_SAVE_FAILED", {"order": "26901,0", "error": "FileExistsError"})
        ]

    def test_failed_rewrite_keeps_the_old_file_and_serves_the_new_body(
        self, folder: Path, observer: ObserverSpy, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """A troca que falha não corrompe o arquivo nem deixa temporário."""
        # Given
        pending = PendingOrders()
        pending.save("26901,0", {"n": 1})
        fail_replace(monkeypatch, PermissionError())

        # When
        pending.save("26901,0", {"n": 2})

        # Then
        assert stored(folder / "26901,0.json") == {"n": 1}
        assert [p.name for p in folder.iterdir()] == ["26901,0.json"]
        assert pending.load("26901,0") == {"n": 2}
        assert logged(observer) == [
            ("PENDING_SAVE_FAILED", {"order": "26901,0", "error": "PermissionError"})
        ]

    def test_next_successful_save_drops_the_memory_copy(
        self, folder: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Com o disco de volta, o que se lê é o gravado agora."""
        # Given
        pending = PendingOrders()
        with monkeypatch.context() as broken:
            fail_replace(broken, PermissionError())
            pending.save("26901,0", {"n": 1})

        # When
        pending.save("26901,0", {"n": 2})

        # Then
        assert pending.load("26901,0") == {"n": 2}
        assert stored(folder / "26901,0.json") == {"n": 2}

    def test_delete_clears_the_memory_copy(
        self, folder: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Pedido que só estava em memória também é apagado."""
        # Given
        pending = PendingOrders()
        fail_replace(monkeypatch, PermissionError())
        pending.save("26901,0", {"n": 1})

        # When
        pending.delete("26901,0")

        # Then
        assert pending.load("26901,0") is None

    def test_no_temporary_left_on_an_unexpected_interruption(
        self, folder: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Interrupção que não é erro de disco sobe e não deixa o temporário."""
        # Given
        fail_replace(monkeypatch, KeyboardInterrupt())

        # When
        with pytest.raises(KeyboardInterrupt):
            PendingOrders().save("26901,0", {"n": 1})

        # Then
        assert list(folder.iterdir()) == []


class TestPendingOrdersTestEnvironment:
    def test_memory_only(self, folder: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Nada é criado no disco e outra instância não vê o pedido."""
        # Given
        monkeypatch.setattr(runtime, "environment", Environment.TEST)
        pending = PendingOrders()

        # When
        pending.save("26901,0", {"n": 1})

        # Then
        assert not folder.exists()
        assert pending.load("26901,0") == {"n": 1}
        assert PendingOrders().load("26901,0") is None

    def test_disk_is_neither_read_nor_deleted(
        self, folder: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Um pendente real no disco é invisível e intocável no teste."""
        # Given
        PendingOrders().save("26901,0", {"n": 1})
        monkeypatch.setattr(runtime, "environment", Environment.TEST)
        pending = PendingOrders()

        # When
        result = pending.load("26901,0")
        pending.delete("26901,0")

        # Then
        assert result is None
        assert stored(folder / "26901,0.json") == {"n": 1}
