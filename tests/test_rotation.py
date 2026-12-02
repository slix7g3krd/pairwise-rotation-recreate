import pytest
import mobile.rotation as mod

CASES = [
    ("rot_draft_persist", (1,)),
    ("rot_playback_restore", (1,)),
    ("rot_config_generation", (1,)),
    ("rot_request_cancel", (1,)),
    ("rot_frame_budget", (1,)),
    ("rot_single_instance", (1,)),
    ("load_rotation", (1,)),
    ("build_rotation", (1,)),
    ("render_rotation", (1,)),
    ("validate_rotation", (1,)),
    ("metrics_rotation", (1,)),
    ("audit_rotation", (1,)),
    ("fallback_rotation", (1,)),
    ("determinism_rotation", (1,)),
    ("replay_rotation", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
