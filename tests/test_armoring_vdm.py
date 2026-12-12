from aisframe.armoring.nmea_crc import verify_sentence
from aisframe.armoring.six_bit import decode_payload
from aisframe.bitregistry.registry import discover_faults
from aisframe.vdm.parser import parse_vdm_line
from aisframe.vdm.reassembler import VdmReassembler


def test_verify_sample_line():
    line = "!AIVDM,1,1,,A,13HOI:0P0000VOHLCnHQKwvL05Ip,0*23"
    ok, msg = verify_sentence(line)
    assert ok, msg


def test_parse_and_decode_payload():
    line = "!AIVDM,1,1,,B,133m@ogP00PD;88MD5MTDww@2D7k,0*46"
    parsed = parse_vdm_line(line)
    assert parsed is not None
    raw = decode_payload(parsed.payload)
    assert len(raw) > 4


def test_reassembler_two_part():
    a = "!AIVDM,2,1,1,A,55?MbV02;H;s<HtKR20EHE:8DP@T4@Dn2222222216L961O5Gf0NSQEp6ClRp0,0*67"
    b = "!AIVDM,2,2,1,A,88888888888888880,2*25"
    engine = VdmReassembler()
    r1 = engine.ingest(parse_vdm_line(a))
    assert not r1.ok
    r2 = engine.ingest(parse_vdm_line(b))
    assert r2.ok
    assert len(r2.armored) > 10


def test_fault_registry_count():
    faults = discover_faults()
    assert len(faults) == 15
    slugs = {row["slug"] for row in faults}
    assert "sixbit_armor_gap" in slugs
    assert "track_mix_draft" in slugs