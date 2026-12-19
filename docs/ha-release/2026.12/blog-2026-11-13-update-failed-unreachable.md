# Log unreachable devices at info level with UpdateFailedUnreachable

Fetched from https://contributors.home-assistant.io/blog/2026/11/13/update-failed-unreachable/
Copyright (c) Home Assistant contributors. home-assistant/contributors.home-assistant.io publishes no licence; this copy is kept for reference and attribution only.
Modified: converted from HTML to plain text by `scripts/fetch_ha_sources.py`. It keeps the article body and loses everything the markup carried — navigation and chrome, link targets, image alt text, table and list structure, and code formatting. No wording has been changed, added or reordered.

Blog

Log unreachable devices at info level with UpdateFailedUnreachable

Shay LevyNovember 13, 2026·1 min read

Core and integrations

Home Assistant Core 2026.12 adds UpdateFailedUnreachable to the data update coordinator. Raise it from _async_update_data when the device or service cannot be reached. The coordinator logs the first failure at info level, instead of error, which is what the log-when-unavailable rule of the quality scale asks for.

Why

The log-when-unavailable rule asks you to log once at info level when the device or service cannot be reached, and once when it can be reached again. With a coordinator, the second message was already there: Fetching <name> data recovered is logged at info level. The first one was not. Raising UpdateFailed logs Error fetching <name> data: <message> at error level, so an integration that moved to a coordinator started logging an error every time its device went offline.

How to use it

UpdateFailedUnreachable is a subclass of UpdateFailed, so it behaves the same way: the entities of the coordinator become unavailable, the coordinator tries again at the next interval, and retry_after works too. Only the log message is different: the first failure is logged once at info level, as <name> is unavailable: <message>.

Python

from homeassistant.helpers.update_coordinator import (
DataUpdateCoordinator,
UpdateFailedUnreachable,
)

class MyCoordinator(DataUpdateCoordinator[MyData]):
"""Fetch data for all entities."""

async def _async_update_data(self) -> MyData:
"""Fetch the latest data."""
try:
return await self.client.get_data()
except MyConnectionError as err:
raise UpdateFailedUnreachable(
translation_domain=DOMAIN,
translation_key="update_unreachable",
) from err

See the pull request for the full change, and Fetching data for more about the coordinator and its exceptions.
