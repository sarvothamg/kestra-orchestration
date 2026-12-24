"""Standalone fictional offline personal lab."""
def orchestrate(stages, inputs):
    """A fail-closed dry run: each stage is a named pure local validation."""
    required=("inventory_valid","network_ready","approval_recorded")
    trace=[]
    if tuple(stages)!=required: raise ValueError("unexpected stage sequence")
    for stage in stages:
        passed=inputs.get(stage) is True
        trace.append({"stage":stage,"status":"PASS" if passed else "BLOCKED"})
        if not passed: return {"status":"BLOCKED","trace":trace,"execution":"none"}
    return {"status":"READY_FOR_REVIEW","trace":trace,"execution":"none"}
