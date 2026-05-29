"""Testes das estações de processamento (core/processing + entities/station)."""

from chocolate_factory.entities.station import (
    BREAK_DURATION,
    DRY_DURATION,
    StationBreak,
    StationDry,
    StationMold,
    StationRoast,
)


def test_break_produces_raw_beans_output():
    st = StationBreak((0, 0))
    assert not st.busy and not st.has_output()
    st.begin()
    assert st.busy
    st.update(BREAK_DURATION - 0.1)
    assert st.busy and not st.has_output()      # ainda processando
    st.update(0.2)
    assert not st.busy and st.has_output()       # concluiu
    assert st.output == "raw_beans"
    assert st.take_output() == "raw_beans"
    assert not st.has_output()                   # volta a ociosa


def test_idle_update_does_nothing():
    st = StationDry((0, 0))
    assert st.update(5.0) is None
    assert not st.busy and not st.has_output()


def test_accepts_only_matching_input():
    dry = StationDry((0, 0))
    assert dry.accepts("raw_beans") is True
    assert dry.accepts("dried_beans") is False   # tipo errado
    dry.begin()
    assert dry.accepts("raw_beans") is False      # ocupada não aceita


def test_progress_fraction():
    st = StationDry((0, 0))
    st.begin()
    st.update(DRY_DURATION / 2)
    assert 0.4 <= st.progress <= 0.6


def test_full_chain_types():
    # input/output de cada estação cobre a cadeia raw->dried->roasted->chocolate
    assert StationBreak((0, 0)).output_type == "raw_beans"
    assert StationDry((0, 0)).input_type == "raw_beans"
    assert StationDry((0, 0)).output_type == "dried_beans"
    assert StationRoast((0, 0)).input_type == "dried_beans"
    assert StationRoast((0, 0)).output_type == "roasted_mass"
    assert StationMold((0, 0)).input_type == "roasted_mass"
    assert StationMold((0, 0)).output_type == "chocolate"
