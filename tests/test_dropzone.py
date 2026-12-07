import pytest
import web.dropzone as mod

CASES = [
    ("dpz_queue_concurrency", (1,)),
    ("dpz_directory_expand", (1,)),
    ("dpz_drop_hit", (1,)),
    ("dpz_add_order", (1,)),
    ("dpz_delete_abort", (1,)),
    ("dpz_retry_each", (1,)),
    ("load_dropzone", (1,)),
    ("build_dropzone", (1,)),
    ("render_dropzone", (1,)),
    ("validate_dropzone", (1,)),
    ("metrics_dropzone", (1,)),
    ("audit_dropzone", (1,)),
    ("fallback_dropzone", (1,)),
    ("determinism_dropzone", (1,)),
    ("replay_dropzone", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
