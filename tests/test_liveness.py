"""Each poll the ECB answers is a sign of life (ruling 418): the liveness of
each dataset it read, recorded once a poll; none for a poll that failed."""

from __future__ import annotations

import logging
from pathlib import Path

import meridian
import pytest
from meridian.plugin.v1 import operations_pb2 as ops

from ecb.declared import ECB_ESTR, ECB_FX, ECB_YC
from ecb.portal import Fetched, PortalUnreachable, SyntheticPortal

from conftest import curve_feed, estr_feed, feed, lake_of, recorder


def _alive(work: object) -> list[str]:
    """Each dataset whose liveness the lake was sent, in order."""
    sent = lake_of(work).on("RecordLiveness")  # type: ignore[arg-type]
    return [held.dataset for params in sent for held in params.liveness]


class Offline(SyntheticPortal):
    mode = "live"

    async def get(self, path: str, modified_since: str = "") -> Fetched:
        raise PortalUnreachable(f"https://data-api.ecb.europa.eu{path}: ConnectionRefusedError")


async def test_an_answered_poll_of_the_rates_records_their_liveness(tmp_path: Path) -> None:
    work = feed(tmp_path)
    await work.check()
    assert _alive(work) == [work.wants.dataset(ECB_FX)]
    held = lake_of(work).on("RecordLiveness")[0].liveness[0]
    assert held.alive_at_ns > 0
    assert held.venue_id == ""


async def test_each_answered_poll_records_it_once_even_unchanged(tmp_path: Path) -> None:
    work = feed(tmp_path)
    await work.check()
    await work.check()
    assert _alive(work) == [work.wants.dataset(ECB_FX)] * 2


async def test_an_answered_poll_of_estr_records_its_liveness(tmp_path: Path) -> None:
    work = estr_feed(tmp_path)
    await work.check()
    assert _alive(work) == [work.fx.wants.dataset(ECB_ESTR)]


async def test_an_answered_poll_of_the_curves_records_their_liveness(tmp_path: Path) -> None:
    work = curve_feed(tmp_path)
    await work.check()
    assert _alive(work) == [work.fx.wants.dataset(ECB_YC)]


async def test_a_failed_poll_records_no_liveness(tmp_path: Path) -> None:
    for work in (
        feed(tmp_path / "fx", portal=Offline()),
        estr_feed(tmp_path / "estr", portal=Offline()),
        curve_feed(tmp_path / "yc", portal=Offline()),
    ):
        assert await work.check() is None
        assert _alive(work) == []


async def test_a_refused_liveness_is_said_and_the_poll_goes_on(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    plugin = recorder()

    def refused(params: ops.RecordLivenessParams) -> ops.RecordLivenessResult:
        raise meridian.MeridianError("refused for the test")

    plugin.answer("RecordLiveness", refused)
    work = feed(tmp_path, plugin)
    with caplog.at_level(logging.WARNING, logger="ecb"):
        outcome = await work.check()
    assert outcome is not None and outcome.recorded
    assert work.status.error == ""
    assert "liveness" in caplog.text
