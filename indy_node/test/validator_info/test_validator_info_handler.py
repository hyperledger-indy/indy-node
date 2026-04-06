import pytest

from indy_common.constants import VALIDATOR_INFO
from plenum.common.constants import TXN_TYPE, DATA
from plenum.common.types import f
from plenum.test.helper import sdk_gen_request, sdk_sign_request_objects


def test_validator_info_handler(monkeypatch,
                                sdk_wallet_trustee,
                                txnPoolNodeSet,
                                looper):

    op = {
        TXN_TYPE: VALIDATOR_INFO
    }
    req_obj = sdk_gen_request(op, identifier=sdk_wallet_trustee[1])
    req_obj.signature = "signature"

    def is_ack(req_key, frm):
        assert (req_obj.identifier, req_obj.reqId) == req_key

    def is_reply_correct(resp, frm):
        _comparison_reply(resp, req_obj)

    node = txnPoolNodeSet[0]
    monkeypatch.setattr(node, 'transmitToClient', is_reply_correct)
    monkeypatch.setattr(node, 'send_ack_to_client', is_ack)
    node.process_action(req_obj, None)


def _comparison_reply(resp, req_obj):
    assert resp.result[f.IDENTIFIER.nm] == req_obj.identifier
    assert resp.result[f.REQ_ID.nm] == req_obj.reqId
    assert resp.result[TXN_TYPE] == VALIDATOR_INFO
    assert resp.result[DATA] is not None


def test_validator_info_handler_includes_authenticated_extra_metrics(monkeypatch,
                                                                     sdk_wallet_trustee,
                                                                     txnPoolNodeSet,
                                                                     looper):
    op = {
        TXN_TYPE: VALIDATOR_INFO
    }
    req_obj = sdk_gen_request(op, identifier=sdk_wallet_trustee[1])
    req_obj.signature = "signature"

    expected_software = {"Software": {"indy-node": "test-version"}}
    expected_extractions = {"Extractions": {"cpu": "details"}}
    expected_disk = {"Disk": {"node": "100G"}}

    node = txnPoolNodeSet[0]
    info_tool = node._info_tool
    monkeypatch.setattr(info_tool, "info", {"Node_info": {"Name": "Alpha"}})
    monkeypatch.setattr(info_tool, "_generate_software_info", lambda: expected_software)
    monkeypatch.setattr(info_tool, "extractions", expected_extractions)
    monkeypatch.setattr(info_tool, "node_disk_size", expected_disk)

    def is_ack(req_key, frm):
        assert (req_obj.identifier, req_obj.reqId) == req_key

    def is_reply_correct(resp, frm):
        _comparison_reply(resp, req_obj)
        assert resp.result[DATA]["Node_info"]["Name"] == "Alpha"
        assert resp.result[DATA]["Software"] == expected_software["Software"]
        assert resp.result[DATA]["Extractions"] == expected_extractions["Extractions"]
        assert resp.result[DATA]["Disk"] == expected_disk["Disk"]
        assert resp.result[DATA]["Memory_profiler"] == []

    monkeypatch.setattr(node, 'transmitToClient', is_reply_correct)
    monkeypatch.setattr(node, 'send_ack_to_client', is_ack)
    node.process_action(req_obj, None)

