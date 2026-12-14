"""T8910 status LED: hardware-validated parameter 1607."""

from __future__ import annotations

import pytest

from eufy_home_security.devices.model_settings import (
    SettingControl,
    SettingKind,
    WriteContext,
    WritePath,
    settings_of,
)

CHILD = WriteContext(
    standalone=False,
    channel=35,
    device_sn="T8910SYNTHETIC01",
    station_sn="T8010SYNTHETIC01",
)


def test_t8910_led_is_a_writable_boolean_switch() -> None:
    setting = settings_of("T8910")["led_on_off"]
    assert setting.name == "Status LED"
    assert setting.kind is SettingKind.BOOL
    assert setting.control is SettingControl.SWITCH
    assert setting.writable


@pytest.mark.parametrize(
    ("raw", "expected"),
    [("0", False), ("1", True), (None, None), ("2", None), ("", None)],
)
def test_t8910_led_decode(raw: str | None, expected: bool | None) -> None:
    setting = settings_of("T8910")["led_on_off"]
    assert setting.decode(raw) is expected


@pytest.mark.parametrize("enabled", [False, True])
def test_t8910_led_encode(enabled: bool) -> None:
    setting = settings_of("T8910")["led_on_off"]
    wire = setting.encode(enabled, CHILD)
    assert wire.path is WritePath.ECB
    assert wire.cmd == 1607
    assert wire.value == int(enabled)
    assert wire.params == {"value": int(enabled)}
    assert wire.updates == ((1607, str(int(enabled))),)
