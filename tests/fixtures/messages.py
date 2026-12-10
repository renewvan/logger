"""Fixture renewvan-bus (topic, payload) pairs, JSON-encoded scalars per the
driver publisher convention (see hub/driver-tank/driver_tank/driver.py:
`publisher.publish(topic, json.dumps(value))`).
"""

# Logged tank fields.
TANK_LEVEL_PCT = ("renewvan/entity/tank/fresh/level_pct", "63.5")
TANK_STATUS = ("renewvan/entity/tank/grey/status", '"open_circuit"')

# Excluded tank identity fields — static config, not time-series history.
TANK_FLUID_TYPE = ("renewvan/entity/tank/fresh/fluid_type", '"fresh_water"')
TANK_CAPACITY_L = ("renewvan/entity/tank/fresh/capacity_l", "95")

# Relay.
RELAY_STATE_ON = ("renewvan/entity/relay/lights/state", "true")
RELAY_STATE_OFF = ("renewvan/entity/relay/fan/state", "false")

# Battery.
BATTERY_SOC_PCT = ("renewvan/entity/battery/house/soc_pct", "87.2")
BATTERY_VOLTAGE_V = ("renewvan/entity/battery/house/voltage_v", "13.1")
BATTERY_CURRENT_A = ("renewvan/entity/battery/house/current_a", "-4.6")
BATTERY_POWER_W = ("renewvan/entity/battery/house/power_w", "-60.3")
BATTERY_TEMPERATURE_C = ("renewvan/entity/battery/house/temperature_c", "21.5")
BATTERY_CHARGE_STATE = ("renewvan/entity/battery/house/charge_state", '"absorption"')

# Router (values from the live capture).
ROUTER_SIGNAL_RSRP_DBM = ("renewvan/entity/router/main/signal_rsrp_dbm", "-85")
ROUTER_SIGNAL_RSRQ_DB = ("renewvan/entity/router/main/signal_rsrq_db", "-10")
ROUTER_SIGNAL_SINR_DB = ("renewvan/entity/router/main/signal_sinr_db", "6")
ROUTER_SIGNAL_RSSI_DBM = ("renewvan/entity/router/main/signal_rssi_dbm", "-54")
ROUTER_OPERATOR = ("renewvan/entity/router/main/operator", '"26203"')
ROUTER_NETWORK_TYPE = ("renewvan/entity/router/main/network_type", '"lte"')
ROUTER_UPTIME_S = ("renewvan/entity/router/main/uptime_s", "826671")
ROUTER_DATA_TX_B = ("renewvan/entity/router/main/data_used_month_tx_b", "140194858")
ROUTER_DATA_RX_B = ("renewvan/entity/router/main/data_used_month_rx_b", "385092522")

# The RUT's raw vendor payload — deliberately not logged (what keeps vendor
# JSON out of InfluxDB).
ROUTER_RAW = ("renewvan/entity/router/main/raw", '{"gsm":{"rsrp":-85}}')

# Temperature probe (DS18B20 / Pi CPU, renewvan/driver-temperature).
TEMPERATURE_C = ("renewvan/entity/temperature/fridge/temperature_c", "4.2")
TEMPERATURE_STATUS = ("renewvan/entity/temperature/fridge/status", '"ok"')

# Excluded temperature identity fields — static config, not time-series history.
TEMPERATURE_UNIT = ("renewvan/entity/temperature/fridge/unit", '"F"')

# Unrecognized domain/topic shape.
UNKNOWN_DOMAIN = ("renewvan/entity/climate/cabin/temperature_c", "22.0")
MALFORMED_TOPIC = ("renewvan/entity/tank/fresh", "1")
