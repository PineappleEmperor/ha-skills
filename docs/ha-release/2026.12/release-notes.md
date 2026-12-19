# 2026.12: Under cover 🪟 — backward-incompatible changes

Fetched from https://raw.githubusercontent.com/home-assistant/home-assistant.io/master/source/_posts/2026-12-02-release-202612.markdown
Copyright (c) Home Assistant contributors. Licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/), per LICENSE.md of home-assistant/home-assistant.io.
Modified: this is the *Backward-incompatible changes* section of the post's own source markdown, cut at the surrounding `##` headings by `scripts/fetch_ha_sources.py`. Nothing inside it has been changed, added or reordered; the rest of the post — the feature write-ups and the patch-release changelogs — is not kept.

## Backward-incompatible changes

We do our best to avoid making changes to existing functionality that might unexpectedly impact your Home Assistant installation. Unfortunately, sometimes it is inevitable.

We always make sure to document these changes to make the transition as easy as possible for you. This release has the following backward-incompatible changes:

{% details "AccuWeather" %}

The values of two AccuWeather sensor attributes have changed so they can be translated:

- The `direction` attribute of the forecast `Wind speed day`, `Wind speed night`, `Wind gust speed day` and `Wind gust speed night` sensors is now lowercase, for example `nw` instead of `NW`.
- The `level` attribute of the `UV index` sensor is now `very_high` instead of `very high`. The other levels (`low`, `moderate`, `high`, `extreme`) are unchanged.

If you use these attribute values in automations, scripts or templates, update them to the new values.

([@bieniu] - [#194057]) ([AccuWeather documentation])

[#194057]: https://github.com/home-assistant/core/pull/194057
[AccuWeather documentation]: /integrations/accuweather/

{% enddetails %}

{% details "AprilAire" %}

The AprilAire integration now identifies a thermostat by its MAC address in the standard zero-padded form (for example `b4:82:55:00:1a:05`). Earlier versions dropped the leading zero of some parts of the address (`b4:82:55:0:1a:5`).

If your thermostat's MAC address is affected, its configuration entry, device and entities are migrated to the corrected address automatically the first time Home Assistant starts after the update. Entity IDs, names, areas and history are kept, and no action is needed.

The migration cannot be undone. If you later downgrade to an earlier Home Assistant version, a migrated AprilAire entry will fail to set up with an "Invalid MAC address" error.

([@chamberlain2007] - [#186563]) ([AprilAire documentation])

[@chamberlain2007]: https://github.com/chamberlain2007
[#186563]: https://github.com/home-assistant/core/pull/186563
[AprilAire documentation]: /integrations/aprilaire/

{% enddetails %}

{% details "ESPHome" %}

Timers set by voice on ESPHome voice satellites now belong to the satellite's timer list entity. Reloading the ESPHome integration now clears its active and paused timers. Avoid reloading while timers are running, or set them again after the reload. As before, timers are kept in memory only and are lost when Home Assistant restarts.

([@synesthesiam] - [#193495]) ([ESPHome documentation]) ([Timer list documentation])

[#193495]: https://github.com/home-assistant/core/pull/193495
[ESPHome documentation]: /integrations/esphome/
[Timer list documentation]: /integrations/timer_list/

{% enddetails %}

{% details "Bitcoin" %}

The Bitcoin sensors now report numbers instead of rounded text. Templates and automations get the full value, for example `6448.36` instead of `6448.4`; the dashboard still rounds it for display. The statistics timestamp is now a date and time instead of a number of milliseconds.

The blocks size now has a unit. Setups that already existed keep showing bytes, new setups show megabytes. You can change the unit in the entity settings.

Most sensors now keep long-term statistics. The exchange rate does not, because its unit is the currency you selected; the market price in USD does.

([@Nihvel] - [#189510]) ([Bitcoin documentation])

[@Nihvel]: https://github.com/Nihvel
[#189510]: https://github.com/home-assistant/core/pull/189510
[Bitcoin documentation]: /integrations/bitcoin/

{% enddetails %}

{% details "BSB-LAN" %}

The climate target temperature now shows the setpoint the controller applies, instead of always the comfort setpoint. In heat, changing it changes the comfort or reduced setpoint in effect, and in auto and off it does nothing. To change the other setpoints, use the new comfort and reduced temperature entities.

The `none` preset is replaced by `comfort`. In auto, presets now temporarily override the time program instead of switching to permanent reduced mode, which now shows as `heat` with the `eco` preset. Devices on the PPS bus no longer have presets.

([@piitaya] - [#187891]) ([BSB-LAN documentation])

[#187891]: https://github.com/home-assistant/core/pull/187891
[BSB-LAN documentation]: /integrations/bsblan/

---

The water heater target temperature now shows the setpoint the controller applies, instead of always the nominal setpoint. In performance and eco, changing it changes the nominal or reduced setpoint in effect, and in off it does nothing. To change the other setpoint, use the new nominal and reduced temperature entities.

([@piitaya] - [#188197]) ([BSB-LAN documentation])

[#188197]: https://github.com/home-assistant/core/pull/188197

{% enddetails %}

{% details "BleBox devices" %}

Toggling the tilt of a BleBox shutter with 180 degree slats that are closed at 100 now opens them. Before, it moved them to the other closed end, 0. To close them at 0, use the close tilt action instead.

([@piitaya] - [#194416]) ([BleBox devices documentation])

[#194416]: https://github.com/home-assistant/core/pull/194416
[BleBox devices documentation]: /integrations/blebox/

{% enddetails %}

{% details "Crownstone" %}

The Crownstone integration has been removed. Crownstone has largely left its consumer smart home business: the Android app was removed from the Google Play Store in 2024, and the Crownstone Cloud service, which the integration depended on, has shut down. You can remove the integration from **Settings** > **Devices & services**.

([@tr4nt0r] - [#190620]) ([Crownstone documentation])

[#190620]: https://github.com/home-assistant/core/pull/190620
[Crownstone documentation]: /integrations/crownstone/

{% enddetails %}

{% details "Cover and Lutron Caséta" %}

Toggling the tilt of a Lutron Caseta tilt-only blind that is closed at 100 now opens the slats. Before, it moved them to the other closed end, 0. To close them at 0, use the close tilt action instead.

([@piitaya] - [#194017]) ([Cover documentation]) ([Lutron Caséta documentation])

[#194017]: https://github.com/home-assistant/core/pull/194017
[Cover documentation]: /integrations/cover/
[Lutron Caséta documentation]: /integrations/lutron_caseta/

{% enddetails %}

{% details "Cover and Overkiz" %}

Opening the tilt of a Somfy bioclimatic pergola now turns the slats to vertical, at tilt 60, where they let the most light through. Before, it sent the open command of the pergola, which turns them further. To get that position back, set the tilt position to 100.

([@piitaya] - [#194027]) ([Cover documentation]) ([Overkiz documentation])

[#194027]: https://github.com/home-assistant/core/pull/194027
[Overkiz documentation]: /integrations/overkiz/

{% enddetails %}

{% details "Cover and Qbus" %}

Toggling the tilt of Qbus slats that are closed at 100 now opens them. Before, it moved them to the other closed end, 0. To close them at 0, use the close tilt action instead.

([@piitaya] - [#194019]) ([Cover documentation]) ([Qbus documentation])

[#194019]: https://github.com/home-assistant/core/pull/194019
[Qbus documentation]: /integrations/qbus/

{% enddetails %}

{% details "Event and Universal Devices ISY/IoX" %}

ISY994 button event entities now use the revised standard button event types. The `press_end` event type is replaced by `single_press`, and `multi_press_end` is replaced by `multi_press`. The `multi_press_count` event attribute is renamed to `press_count`. Automations, scripts and templates that check the `event_type` or `multi_press_count` attribute of ISY994 button event entities need to be updated.

([@abmantis] - [#188103]) ([Event documentation]) ([Universal Devices ISY/IoX documentation])

[#188103]: https://github.com/home-assistant/core/pull/188103
[Event documentation]: /integrations/event/
[Universal Devices ISY/IoX documentation]: /integrations/isy994/

{% enddetails %}

{% details "Fitbit" %}

The **Fitbit** integration has been removed because Google permanently shut down the legacy Fitbit Web API and its OAuth endpoints on November 2, 2026. Because legacy Fitbit OAuth credentials and tokens do not carry over to Google's new API, automatic migration is not possible.

To continue accessing your Fitbit data in Home Assistant, set up the [Google Health integration](/integrations/google_health/), remove your existing Fitbit integration entries from **Settings** > **Devices & services**, and optionally delete any unused Fitbit OAuth credentials in **Application credentials**.

([@allenporter] - [#191154]) ([Fitbit documentation])

[#191154]: https://github.com/home-assistant/core/pull/191154
[Fitbit documentation]: /integrations/fitbit/

{% enddetails %}

{% details "Fuelprices.dk" %}

When Fuelprices.dk includes a station in its response but omits a product's price, the price sensor now shows `unknown` instead of `unavailable`. If an automation or dashboard checks for `unavailable` to detect missing prices, include `unknown` in that check. This lets Home Assistant distinguish a missing price from a station or service outage.

([@MTrab] - [#193780]) ([Fuelprices.dk documentation])

[@MTrab]: https://github.com/MTrab
[#193780]: https://github.com/home-assistant/core/pull/193780
[Fuelprices.dk documentation]: /integrations/fuelprices_dk/

---

Fuelprices.dk now logs temporary polling failures at `info` level. These failures no longer fire `system_log_event`. If you use that event in an automation to detect Fuelprices.dk outages, change the trigger to watch for a Fuelprices.dk price sensor becoming `unavailable`.

([@MTrab] - [#193785]) ([Fuelprices.dk documentation])

[#193785]: https://github.com/home-assistant/core/pull/193785

{% enddetails %}

{% details "GeoNet NZ Quakes" %}

A custom scan interval set in YAML is now ignored. The integration now always updates every 5 minutes.

([@tr4nt0r] - [#188964]) ([GeoNet NZ Quakes documentation])

[#188964]: https://github.com/home-assistant/core/pull/188964
[GeoNet NZ Quakes documentation]: /integrations/geonetnz_quakes/

{% enddetails %}

{% details "GeoNet NZ Volcano" %}

A custom scan interval set in YAML is now ignored. The integration now always updates every 5 minutes.

([@tr4nt0r] - [#189371]) ([GeoNet NZ Volcano documentation])

[#189371]: https://github.com/home-assistant/core/pull/189371
[GeoNet NZ Volcano documentation]: /integrations/geonetnz_volcano/

{% enddetails %}

{% details "Home Assistant Supervisor" %}

The `supervisor/api` websocket command now requires an administrator user. Non-administrator users could previously use it to read add-on info and to create and validate ingress sessions for any add-on. The Home Assistant frontend no longer uses it for non-administrators, so this only affects custom clients that call `supervisor/api` with a non-administrator user. Such clients need to use the `supervisor/ingress/info`, `supervisor/ingress/session` and `supervisor/ingress/validate_session` commands instead, which only allow add-ons whose ingress panel is not administrator-only.

([@agners] - [#188782]) ([Home Assistant Supervisor documentation])

[@agners]: https://github.com/agners
[#188782]: https://github.com/home-assistant/core/pull/188782
[Home Assistant Supervisor documentation]: /integrations/hassio/

---

If you use the community app Home Assistant Matter Hub, update it to [version 2.1.0](https://github.com/RiDDiX/home-assistant-matter-hub/releases/tag/v2.1.0) or newer. Older versions can no longer be opened from the sidebar. The archived [t0bst4r/home-assistant-matter-hub](https://github.com/t0bst4r/home-assistant-matter-hub) won't get a fix, so if you still use that one, [migrate](https://github.com/RiDDiX/home-assistant-matter-hub#migration-from-t0bst4r) to the RiDDiX version.

For app developers: requests through ingress now include the standard `X-Forwarded-Prefix` header, with the same value as `X-Ingress-Path`. `X-Ingress-Path` is deprecated and will be removed in Home Assistant 2027.12. Use one of the two headers, not both, or the ingress path is applied twice.

([@felipecrs] - [#193747]) ([Home Assistant Supervisor documentation])

[@felipecrs]: https://github.com/felipecrs
[#193747]: https://github.com/home-assistant/core/pull/193747

{% enddetails %}

{% details "HomeKit Device" %}

HomeKit accessories with more than one outlet or light of the same kind, such as power strips, now get a child device for each outlet or light. The entities of each part move to its child device.

Entity IDs, history and the names you set yourself are kept, but the displayed names change: an outlet you renamed to "Kettle" now shows the name of its child device in front, for example "Eve Energy Strip 1 Kettle". To get a short name, rename the child device and turn on **Main entity of the device** for the entity. Templates and notifications that use the `friendly_name` attribute of these entities may show a different name.

([@stoppyz0r] - [#191607]) ([HomeKit Device documentation])

[@stoppyz0r]: https://github.com/stoppyz0r
[@TheJulianJES]: https://github.com/TheJulianJES
[#191607]: https://github.com/home-assistant/core/pull/191607
[HomeKit Device documentation]: /integrations/homekit_controller/

{% enddetails %}

{% details "Home Connect" %}

If the country of your Home Assistant is set to China, Home Connect now uses the Home Connect servers for China. You might need to turn on the **Sync to China** option for your application in the Home Connect developer portal.

([@Diegorro98] - [#191033]) ([Home Connect documentation])

[@Diegorro98]: https://github.com/Diegorro98
[#191033]: https://github.com/home-assistant/core/pull/191033
[Home Connect documentation]: /integrations/home_connect/

{% enddetails %}

{% details "iZone" %}

The `exclude` option in the iZone YAML configuration no longer has any effect. Controllers listed in it now show up as discovered devices. Add them, or select **Ignore** to hide them. Then remove `exclude` from your `configuration.yaml` file.

([@Swamp-Ig] - [#192023]) ([iZone documentation])

[#192023]: https://github.com/home-assistant/core/pull/192023
[iZone documentation]: /integrations/izone/

---

In unusual iZone setups with unusual upgrade histories, config entries from before 2026.8 that list more than one controller are now removed, with a repair listing the controller IDs. Add your controller again to restore it.

([@Swamp-Ig] - [#192456]) ([iZone documentation])

[#192456]: https://github.com/home-assistant/core/pull/192456

{% enddetails %}

{% details "Matter" %}

Matter devices that expose the same kind of outlet on several endpoints, such as the sockets of a multi-socket smart plug, are now represented as separate child devices when the device names them, with semantic tags or a known label.

Previously all non-bridged endpoints of a node were collapsed onto a single device and the duplicated entities were disambiguated with a numeric or label suffix, for example `Switch (top)` and `Switch (bottom)`. Each such outlet now becomes its own child device of the main device, named for example `Top`, `Bottom` or `Channel 1`, and its entities drop the suffix.

Existing entities keep their entity IDs and keep working in automations, scripts and dashboards, and targeting the main device still controls all of its child devices. The affected entities do move onto new child devices though, which is semantically a breaking change, so device based grouping or per entity customizations on those entities may need to be reviewed after the update.

The `friendly_name` of the affected entities changes, because the displayed name is built from the entity's own device and its entity name. On the Eve Energy dual outlet, `switch.eve_energy_20ecn4101_switch_top` goes from `Eve Energy 20ECN4101 Switch (top)` to `Top`. Templates and notifications that use `friendly_name` are affected. If you renamed one of these entities, the child device name replaces the main device's name, for example a renamed `Kettle` on the bottom outlet goes from `Eve Energy 20ECN4101 Kettle` to `Bottom Kettle`.

Only On/Off Plug-in Unit endpoints (outlets and relays) that appear on more than one endpoint of the same device, and that the device names, are split. When the device reports per-outlet power and energy through a separate measurement endpoint linked by Power Topology, those sensors move to the outlet's child device too and lose their numeric suffix. Multi-button remotes, bridged devices and composed appliances are unchanged, apart from the parts of a split outlet, which go to its child device.

([@MartinHjelmare] - [#186033]) ([Matter documentation])

[#186033]: https://github.com/home-assistant/core/pull/186033
[Matter documentation]: /integrations/matter/

---

Matter covers of type shutter, projector screen or unknown used the `awning` device class. Shutters now use `shutter`, and the other types no longer have a device class. If you use the device class in automations, templates or dashboards, update them.

([@piitaya] - [#191820]) ([Matter documentation])

[#191820]: https://github.com/home-assistant/core/pull/191820

{% enddetails %}

{% details "Météo-France" %}

The state of the Météo-France weather alert sensor was always in French (`Vert`, `Jaune`, `Orange`, `Rouge`), whatever the language of Home Assistant. It is now `green`, `yellow`, `orange` or `red`, and shown in your language in the interface. Update the automations, scripts and templates that check the state of this sensor.

([@piitaya] - [#190917]) ([Météo-France documentation])

[#190917]: https://github.com/home-assistant/core/pull/190917
[Météo-France documentation]: /integrations/meteo_france/

{% enddetails %}

{% details "OpenDisplay" %}

The `button_down`/`button_up` event types are deprecated in favor of the standard `press_start`/`press_end` event types, which work with the new `button.pressed` trigger.

For a smoother migration, the deprecated event types are still fired, so existing automations that trigger on them keep working until they are removed in 2027.6. However, the event entity now ends on the standard event type, so automations and templates that read the current `event_type` might need to be adjusted.

([@abmantis] - [#177409]) ([OpenDisplay documentation])

[#177409]: https://github.com/home-assistant/core/pull/177409
[OpenDisplay documentation]: /integrations/opendisplay/

{% enddetails %}

{% details "Overkiz" %}

Somfy RTS tilt-only venetian blinds only turn their slats, so their cover entity now only has tilt actions. The **Open**, **Close**, and **Stop** actions are removed, because they turned the slats to one of the two closed ends. Use the tilt actions instead: **Open tilt** turns the slats to the My position, **Close tilt** closes them, and **Stop tilt** stops them.

The tilt actions no longer turn the slats one step. Use the new **Open tilt one step** and **Close tilt one step** buttons for that.

If your automations or scripts use `cover.open_cover`, `cover.close_cover`, or `cover.stop_cover` on one of these blinds, change them to `cover.open_cover_tilt`, `cover.close_cover_tilt`, or `cover.stop_cover_tilt`, or use the step buttons.

([@bramkragten] - [#194732]) ([Overkiz documentation])

[@bramkragten]: https://github.com/bramkragten
[#194732]: https://github.com/home-assistant/core/pull/194732

{% enddetails %}

{% details "Portainer" %}

Portainer's disk space sensors (container, image and volume disk usage per environment, and the size of each volume) are now disabled by default. They are also disabled on existing installations, because Docker can take a long time to compute them on slower hosts. To keep using a sensor, re-enable it on its entity page; enabled disk space sensors update every 30 minutes.

([@erwindouna] - [#173307]) ([Portainer documentation])

[#173307]: https://github.com/home-assistant/core/pull/173307
[Portainer documentation]: /integrations/portainer/

{% enddetails %}

{% details "Recorder and SQL" %}

SQLAlchemy, the database library behind the recorder and the SQL integration, now URL-decodes the database name or SQLite file path in a database URL. If a database URL you entered has a `%` followed by two hexadecimal digits in the database name or file path, it is now read as an escaped character: a database named `ha%20db` is now read as `ha db`. To keep using the same database, write the `%` as `%25`, for example `mysql://user:password@host/ha%2520db`. Otherwise Home Assistant connects to a different database, or creates a new, empty SQLite database. Usernames, passwords and the default recorder database are not affected.

([@gjohansson-ST] - [#188514]) ([Recorder documentation]) ([SQL documentation])

[#188514]: https://github.com/home-assistant/core/pull/188514
[Recorder documentation]: /integrations/recorder/
[SQL documentation]: /integrations/sql/

{% enddetails %}

{% details "Custom integrations: data entry flows" %}

Custom integrations whose config, options or other data entry flows return a step result with a plain string `type` (such as `"form"` or `"abort"`) instead of the `FlowResultType` enum now fail with a `TypeError`. This has logged a deprecation warning since Home Assistant 2022.7 and was scheduled to stop working in 2025.1. Use the flow helpers, such as `async_show_form`, `async_create_entry` and `async_abort`, or `FlowResultType`, to build step results.

([@gjohansson-ST] - [#189583])

[#189583]: https://github.com/home-assistant/core/pull/189583

{% enddetails %}

{% details "Skybeacon" %}

The Skybeacon temperature and humidity sensors no longer have the `device` and `model` state attributes. They always held the same fixed values (`SKYBEACON` and `1`) and did not describe the actual device. If you use them in templates or automations, remove those references.

([@epenet] - [#189993]) ([Skybeacon documentation])

[#189993]: https://github.com/home-assistant/core/pull/189993
[Skybeacon documentation]: /integrations/skybeacon/

{% enddetails %}

{% details "SmartThings" %}

New SmartThings setups can no longer use the Home Assistant Cloud login. To set up SmartThings, create a [SmartThings Personal Access Token](https://account.smartthings.com/tokens) with the `application` scopes selected, on an account with an active [SmartThings API plan](https://developer.smartthings.com/console/service-integrations/manage-plans). Home Assistant uses the token to create your own SmartThings app. Existing entries that use the Home Assistant Cloud login are moved to this setup the next time they are reauthenticated.

([@julieganzer] - [#191668]) ([SmartThings documentation])

[@julieganzer]: https://github.com/julieganzer
[#191668]: https://github.com/home-assistant/core/pull/191668
[SmartThings documentation]: /integrations/smartthings/

{% enddetails %}

{% details "System Bridge" %}

The System Bridge `power_command`, `open_path`, `open_url`, `send_keypress` and `send_text` actions now need an admin user, as they control the host. Calls from non-admin users fail with an unauthorized error.

These actions also now fail when System Bridge reports an error or the connection is closed, instead of returning the error in the action response. If an automation or script checked the response for an error, handle the failed action instead, for example with `continue_on_error`.

([@timmo001] - [#190128]) ([System Bridge documentation])

[#190128]: https://github.com/home-assistant/core/pull/190128
[System Bridge documentation]: /integrations/system_bridge/

{% enddetails %}

{% details "Tessie" %}

The front trunk, rear trunk and charge port covers of the Tessie integration no longer have the `door` device class, so they are no longer treated as doors of the home, for example in the security dashboard. If you relied on `device_class: door` to find them, use their entity IDs instead.

([@piitaya] - [#191632]) ([Tessie documentation])

[#191632]: https://github.com/home-assistant/core/pull/191632
[Tessie documentation]: /integrations/tessie/

{% enddetails %}

{% details "Tuya" %}

Some Tuya number and sensor entities were reported with an empty unit of measurement (for example UV index, volume or feeder amount). They now have no unit of measurement instead.

Entity values are unchanged. However, for sensors which already have long-term statistics, Home Assistant will report that the unit has changed and will stop generating statistics until this is fixed. To fix it, go to {% my developer_statistics title="**Settings** > **Tools** > **Statistics**" %}, select **Fix issue** next to the sensor, and choose to update the unit of the historic values. This keeps the existing statistics.

([@epenet] - [#194126]) ([Tuya documentation])

[#194126]: https://github.com/home-assistant/core/pull/194126
[Tuya documentation]: /integrations/tuya/

{% enddetails %}

{% details "UniFi Network" %}

UniFi Network port and outlet entities are moved from their network device to child devices. Templates that use `device_entities()` on the parent device will no longer include these entities, and `device_id()` for a port or outlet entity will return its child device instead. Update affected templates to use the child device or refer to the entities directly. Existing entity IDs are preserved.

This groups the controls and measurements belonging to each port or outlet together.

([@Kane610] - [#193596]) ([UniFi Network documentation])

[#193596]: https://github.com/home-assistant/core/pull/193596
[UniFi Network documentation]: /integrations/unifi/

{% enddetails %}

{% details "UniFi Protect" %}

UniFi Protect 7.4 moves alarm management to the global alarm manager of UniFi OS, where the NVR `Alarm Manager` panel no longer works. On those consoles it is replaced by one alarm control panel per arm profile; update automations that use the old panel.

([@RaHehl] - [#194223]) ([UniFi Protect documentation])

[#194223]: https://github.com/home-assistant/core/pull/194223
[UniFi Protect documentation]: /integrations/unifiprotect/

{% enddetails %}

{% details "Utility Meter" %}

Utility meters created in the UI with an offset of 28 days are migrated to an offset of 27 days. They now reset on the 28th day of the period instead of the 29th. An offset of 28 days was never valid: February doesn't have a 29th day, so monthly meters skipped their reset in February, and YAML-configured meters have never accepted it. If you need a reset on a later day of the month, configure the utility meter in YAML with a `cron` pattern.

([@emontnemery] - [#191901]) ([Utility Meter documentation])

[#191901]: https://github.com/home-assistant/core/pull/191901
[Utility Meter documentation]: /integrations/utility_meter/

{% enddetails %}

{% details "Vallox" %}

Several Vallox values have been renamed to support translations:

- The preset modes of the Vallox fan and the states of the **Current profile** sensor: `Home`, `Away`, `Boost`, `Fireplace`, `Extra` and `Auto` are now `home`, `away`, `boost`, `fireplace`, `extra` and `auto`.
- The states of the **Cell state** sensor: `Heat Recovery`, `Cool Recovery`, `Bypass` and `Defrosting` are now `heat_recovery`, `cool_recovery`, `bypass` and `defrosting`.

The dashboard still shows them by name, now translated. If your automations, scripts or templates use the old names, for example in the `fan.set_preset_mode` action, update them to the new names.

([@andre-richter] - [#191917]) ([Vallox documentation])

[@andre-richter]: https://github.com/andre-richter
[#191917]: https://github.com/home-assistant/core/pull/191917
[Vallox documentation]: /integrations/vallox/

{% enddetails %}

{% details "VeSync" %}

VeSync now supports both baskets of a dual chamber air fryer. The existing sensors of these air fryers are renamed to **Basket 1**, for example **Basket 1 current temperature**, and new **Basket 2** sensors are added. The entity IDs of the existing sensors don't change.

([@cdnninja] - [#191014]) ([VeSync documentation])

[#191014]: https://github.com/home-assistant/core/pull/191014
[VeSync documentation]: /integrations/vesync/

{% enddetails %}

{% details "Z-Wave" %}

Several Z-Wave shutter modules now get the device class of what they drive (`shutter`, `blind`, `gate` or `shade`) instead of `window`, and venetian blind modes use `blind` instead of `shutter`. The window triggers and conditions no longer match these covers, so use the cover ones for the new device class instead. If your automations, templates or dashboards rely on the old device class, update them. Covers in gate mode are now exposed as garage doors to HomeKit, Alexa and Google Assistant.

Some Fibaro FGR-223 and Shelly Wave Shutter variants no longer create a separate cover for the slat endpoint. Remove the leftover entity and use the tilt of the main cover.

([@piitaya] - [#191825]) ([Z-Wave documentation])

[#191825]: https://github.com/home-assistant/core/pull/191825
[Z-Wave documentation]: /integrations/zwave_js/

---

Z-Wave covers using the Window Covering command class (like iBlinds v3) now use `blind`, `curtain` or `shade` instead of `window`. The window triggers and conditions no longer match them, so use the cover ones for the new device class instead. To keep the old behavior, set "Type" back to Window in the entity settings.

([@piitaya] - [#191897]) ([Z-Wave documentation])

[#191897]: https://github.com/home-assistant/core/pull/191897

---

With this release, you will need to update your zwave-js-server instance. You must use zwave-js-server 3.12.0 or greater (schema 52).

- If you use the Z-Wave JS app, you need at least version [1.11.0](https://github.com/home-assistant/app-zwave-js/releases/tag/1.11.0).
- If you use the Z-Wave JS UI Docker container, you need at least version [zwave-js/zwave-js-ui@v11.26.2 (release)](https://github.com/zwave-js/zwave-js-ui/releases/tag/v11.26.2).
- If you run your own Docker container or some other installation method, you will need to update your zwave-js-server instance to at least [3.12.0](https://github.com/zwave-js/zwave-js-server/releases/tag/3.12.0).

([@AlCalzone] - [#192310]) ([Z-Wave documentation])

[#192310]: https://github.com/home-assistant/core/pull/192310

---

Toggling the tilt of Z-Wave window covering slats that are closed at 100 now opens them. Before, it moved them to the other closed end, 0. To close them at 0, use the close tilt action instead.

([@piitaya] - [#194420]) ([Z-Wave documentation])

[#194420]: https://github.com/home-assistant/core/pull/194420

{% enddetails %}

{% details "Zigbee Home Automation" %}

Zigbee devices with several identical outputs (multi-gang switches and relays, power strips, dual dimmers and cover modules, dual plugs and dual valves) now get a child device per output, for example `Channel 1` / `Channel 2`, `Left` / `Right` or `Valve 1` / `Valve 2`. Only specific devices are split for now; the list lives in the ZHA library and its quirks. The entities of each output move to its child device, and device-wide entities stay on the main device.

Entity IDs don't change, so automations, scripts and dashboards that use them keep working, and targeting the main device still includes its child devices. Displayed names (`friendly_name`) do change, as they're now built from the child device's name instead of the main device's: for example `<device name> Light` becomes `Channel 2` and `<device name> Power` becomes `Channel 2 Power`. Custom entity names are kept and shown after the child device's name. Device based groupings and customizations may need to be reviewed.

([@TheJulianJES] - [#194481]) ([Zigbee Home Automation documentation])

[#194481]: https://github.com/home-assistant/core/pull/194481
[Zigbee Home Automation documentation]: /integrations/zha/

{% enddetails %}

If you are a custom integration developer and want to learn about changes and new features available for your integration: Be sure to follow the [blog on our contributors site][contributors-blog]. The following changes are the most notable for this release:

- [Apps will lose four default Linux capabilities](https://contributors.home-assistant.io/blog/2026/11/06/apps-fewer-default-capabilities/)
- [Cover entities can describe their tilt position](https://contributors.home-assistant.io/blog/2026/11/25/cover-tilt-position/)
- [Dashboard cards can ship as a ZIP file](https://contributors.home-assistant.io/blog/2026/11/24/dashboard-cards-zip-files/)
- [Deleting the vacuum segments changed repair issue](https://contributors.home-assistant.io/blog/2026/11/24/vacuum-delete-segments-issue/)
- [Deprecated device info constants](https://contributors.home-assistant.io/blog/2026/11/10/device-info-constants/)
- [Dict-style access to device info is deprecated](https://contributors.home-assistant.io/blog/2026/11/19/device-info-mapping/)
- [Frontend component updates in 2026.12](https://contributors.home-assistant.io/blog/2026/11/25/frontend-component-updates-2026.12/)
- [Leave part of your README out of the Marketplace](https://contributors.home-assistant.io/blog/2026/11/25/leave-readme-sections-out-of-the-marketplace/)
- [Live dashboard demos on any web page](https://contributors.home-assistant.io/blog/2026/11/06/live-dashboard-demos-on-any-page/)
- [Log unreachable devices at info level with UpdateFailedUnreachable](https://contributors.home-assistant.io/blog/2026/11/13/update-failed-unreachable/)
- [New integrations now go to the Home Assistant Marketplace](https://contributors.home-assistant.io/blog/2026/12/01/new-integrations-go-to-the-marketplace/)
- [Plain device info dicts are deprecated in Bluetooth data updates](https://contributors.home-assistant.io/blog/2026/11/10/bluetooth-plain-device-info/)
- [Revised standard event types for button event entities](https://contributors.home-assistant.io/blog/2026/11/09/button-event-types-revised/)
- [The multicast plugin is being deprecated](https://contributors.home-assistant.io/blog/2026/11/17/multicast-plugin-deprecation/)

[contributors-blog]: https://contributors.home-assistant.io/blog/
