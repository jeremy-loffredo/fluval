"""Text input for naming a profile before pressing "Save program as profile"."""

from __future__ import annotations

from homeassistant.components.text import TextEntity, TextMode
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import FluvalConfigEntry
from .const import PROFILE_NAME_MAX
from .entity import FluvalEntity

PARALLEL_UPDATES = 0


async def async_setup_entry(
    hass: HomeAssistant, entry: FluvalConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    async_add_entities([FluvalProfileName(entry.runtime_data, "profile_name", "profile_name")])


class FluvalProfileName(FluvalEntity, TextEntity):
    """Optional name used by the "Save program as profile" button (empty = automatic numbering)."""

    _platform = "text"
    _attr_entity_category = EntityCategory.CONFIG
    _attr_mode = TextMode.TEXT
    _attr_native_min = 0
    _attr_native_max = PROFILE_NAME_MAX

    @property
    def available(self) -> bool:
        return True  # local HA input, does not require an active BLE connection

    @property
    def native_value(self) -> str:
        return self.coordinator.profile_name

    async def async_set_value(self, value: str) -> None:
        self.coordinator.set_profile_name(value)
