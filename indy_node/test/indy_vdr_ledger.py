import json

from indy.ledger import append_request_endorser, sign_request, submit_request

try:
    from indy_vdr import ledger as vdr_ledger
except ImportError:  # pragma: no cover - exercised in environments without indy-vdr
    vdr_ledger = None


def _require_vdr():
    if vdr_ledger is None:
        raise ImportError("indy_vdr is required for ledger request builders")
    return vdr_ledger


def _request_body(request):
    return request.body if hasattr(request, "body") else request


async def build_attrib_request(submitter_did, target_did, xhash, raw, enc):
    return _request_body(
        _require_vdr().build_attrib_request(submitter_did, target_did, xhash, raw, enc)
    )


async def build_get_attrib_request(
    submitter_did,
    target_did,
    raw=None,
    xhash=None,
    enc=None,
    seq_no=None,
    timestamp=None,
):
    return _request_body(
        _require_vdr().build_get_attrib_request(
            submitter_did,
            target_did,
            raw=raw,
            xhash=xhash,
            enc=enc,
            seq_no=seq_no,
            timestamp=timestamp,
        )
    )


async def build_schema_request(submitter_did, data):
    return _request_body(_require_vdr().build_schema_request(submitter_did, data))


async def build_get_schema_request(submitter_did, id_):
    return _request_body(_require_vdr().build_get_schema_request(submitter_did, id_))


async def parse_get_schema_response(get_schema_response):
    response = json.loads(get_schema_response)
    result = response.get("result", response)
    data = result.get("data") or {}
    if isinstance(data, str):
        data = json.loads(data)
    if "attr_names" in data and "attrNames" not in data:
        data["attrNames"] = data.pop("attr_names")

    schema_id = result.get("id")
    if not schema_id:
        dest = result.get("dest") or result.get("identifier")
        name = data.get("name")
        version = data.get("version")
        if dest and name and version:
            schema_id = "{}:2:{}:{}".format(dest, name, version)

    if schema_id:
        data.setdefault("id", schema_id)
    data.setdefault("ver", "1.0")
    return schema_id, json.dumps(data)


async def build_cred_def_request(submitter_did, data):
    return _request_body(_require_vdr().build_cred_def_request(submitter_did, data))


async def build_get_cred_def_request(submitter_did, cred_def_id):
    return _request_body(_require_vdr().build_get_cred_def_request(submitter_did, cred_def_id))


async def build_nym_request(submitter_did, target_did, verkey, alias, role):
    return _request_body(
        _require_vdr().build_nym_request(submitter_did, target_did, verkey, alias, role)
    )


async def build_pool_config_request(submitter_did, writes, force):
    return _request_body(_require_vdr().build_pool_config_request(submitter_did, writes, force))


async def build_pool_restart_request(submitter_did, action, datetime=None):
    return _request_body(
        _require_vdr().build_pool_restart_request(submitter_did, action, datetime)
    )


async def build_pool_upgrade_request(
    submitter_did,
    name,
    version,
    action,
    sha256,
    timeout,
    schedule,
    justification,
    reinstall,
    force,
    package,
):
    return _request_body(
        _require_vdr().build_pool_upgrade_request(
            submitter_did,
            name,
            version,
            action,
            sha256,
            timeout,
            schedule,
            justification,
            reinstall,
            force,
            package,
        )
    )


async def build_get_validator_info_request(submitter_did):
    return _request_body(_require_vdr().build_get_validator_info_request(submitter_did))


async def build_acceptance_mechanisms_request(submitter_did, aml, version, aml_context=None):
    return _request_body(
        _require_vdr().build_acceptance_mechanisms_request(
            submitter_did, aml, version, aml_context
        )
    )


async def build_revoc_reg_def_request(submitter_did, data):
    return _request_body(_require_vdr().build_revoc_reg_def_request(submitter_did, data))


async def build_revoc_reg_entry_request(
    submitter_did, revoc_reg_def_id, revoc_def_type, value
):
    return _request_body(
        _require_vdr().build_revoc_reg_entry_request(
            submitter_did, revoc_reg_def_id, revoc_def_type, value
        )
    )


async def build_get_revoc_reg_def_request(submitter_did, revoc_reg_id):
    return _request_body(
        _require_vdr().build_get_revoc_reg_def_request(submitter_did, revoc_reg_id)
    )


async def build_get_revoc_reg_request(submitter_did, revoc_reg_id, timestamp):
    return _request_body(
        _require_vdr().build_get_revoc_reg_request(submitter_did, revoc_reg_id, timestamp)
    )


async def build_get_revoc_reg_delta_request(submitter_did, revoc_reg_id, from_ts, to_ts):
    return _request_body(
        _require_vdr().build_get_revoc_reg_delta_request(
            submitter_did, revoc_reg_id, from_ts, to_ts
        )
    )


async def build_auth_rule_request(
    submitter_did,
    txn_type=None,
    action=None,
    field=None,
    old_value=None,
    new_value=None,
    constraint=None,
    auth_type=None,
    auth_action=None,
):
    return _request_body(
        _require_vdr().build_auth_rule_request(
            submitter_did,
            auth_type or txn_type,
            auth_action or action,
            field,
            old_value,
            new_value,
            constraint,
        )
    )


async def build_get_auth_rule_request(
    submitter_did,
    txn_type=None,
    action=None,
    field=None,
    old_value=None,
    new_value=None,
    auth_type=None,
    auth_action=None,
):
    return _request_body(
        _require_vdr().build_get_auth_rule_request(
            submitter_did,
            auth_type or txn_type,
            auth_action or action,
            field,
            old_value,
            new_value,
        )
    )


async def build_auth_rules_request(submitter_did, rules=None, data=None):
    return _request_body(
        _require_vdr().build_auth_rules_request(submitter_did, rules if rules is not None else data)
    )


async def build_get_nym_request(submitter_did, dest, seq_no=None, timestamp=None):
    return _request_body(
        _require_vdr().build_get_nym_request(submitter_did, dest, seq_no, timestamp)
    )
