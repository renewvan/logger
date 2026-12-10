"""Thin wrapper around the InfluxDB client — the adapter half of the
mapping/adapter seam (see mapping.py). Not unit-tested; a real/dockerized
InfluxDB instance is a manual/smoke check, not a unit-test target.

Writes are batched (one HTTP write per batch, not per message) to spare the
Pi's CPU and SD card. Each point is stamped with its receipt time here, since
the batch reaches InfluxDB later and would otherwise get one shared server time.
"""

from __future__ import annotations

import logging
import time

from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import WriteOptions

from logger.config import InfluxConfig

logger = logging.getLogger(__name__)

# Up to this much history is lost if the process dies without close() (e.g. SIGKILL).
FLUSH_INTERVAL_MS = 10_000
BATCH_SIZE = 1_000


class Writer:
    def __init__(self, config: InfluxConfig) -> None:
        self._bucket = config.bucket
        self._client = InfluxDBClient(url=config.url, token=config.token, org=config.org)
        self._write_api = self._client.write_api(
            write_options=WriteOptions(batch_size=BATCH_SIZE, flush_interval=FLUSH_INTERVAL_MS),
            error_callback=self._on_error,
        )

    def write(self, point: Point) -> None:
        point.time(time.time_ns(), WritePrecision.NS)
        self._write_api.write(bucket=self._bucket, record=point)

    @staticmethod
    def _on_error(conf, data, exception) -> None:  # noqa: ANN001
        logger.error("InfluxDB batch write failed (after retries): %s", exception)

    def close(self) -> None:
        self._write_api.close()  # flushes the pending batch
        self._client.close()
