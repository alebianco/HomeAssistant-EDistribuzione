"""collega_al_padre e come_dict con DeviceInfo come dict (HA < 2026.12) e come
dataclass (HA 2026.12+, dove l'accesso come dizionario è deprecato)."""

from dataclasses import dataclass

import pytest

from custom_components.edistribuzione.device_helpers import collega_al_padre, come_dict

PADRE = {("edistribuzione", "entry")}


@dataclass
class _DeviceInfoDataclass:
    """Come DeviceInfo di HA 2026.12: attributi e as_dict(), niente accesso a chiave."""

    identifiers: set
    name: str | None = None
    via_device_id: str | None = None
    via_device: tuple | None = None

    def as_dict(self) -> dict:
        return {k: v for k, v in vars(self).items() if v is not None}

    def __getitem__(self, key):
        raise AssertionError("accesso come dizionario (deprecato in HA 2026.12)")

    def __setitem__(self, key, value):
        raise AssertionError("accesso come dizionario (deprecato in HA 2026.12)")


@pytest.mark.parametrize(
    ("id_padre", "campo", "valore"),
    [("abc123", "via_device_id", "abc123"), (None, "via_device", ("edistribuzione", "entry"))],
)
def test_collega_al_padre_su_dict(id_padre, campo, valore):
    info = {"identifiers": {("edistribuzione", "pod")}}
    assert collega_al_padre(info, PADRE, id_padre) is info
    assert info[campo] == valore


@pytest.mark.parametrize(
    ("id_padre", "campo", "valore"),
    [("abc123", "via_device_id", "abc123"), (None, "via_device", ("edistribuzione", "entry"))],
)
def test_collega_al_padre_su_dataclass_usa_gli_attributi(id_padre, campo, valore):
    info = _DeviceInfoDataclass(identifiers={("edistribuzione", "pod")})
    assert collega_al_padre(info, PADRE, id_padre) is info
    assert getattr(info, campo) == valore


def test_come_dict():
    assert come_dict({"name": "x"}) == {"name": "x"}
    info = _DeviceInfoDataclass(identifiers={("edistribuzione", "e")}, name="E-Distribuzione")
    assert come_dict(info) == {"identifiers": {("edistribuzione", "e")}, "name": "E-Distribuzione"}
