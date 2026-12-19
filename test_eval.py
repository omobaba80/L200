import pytest
from main import TAMCoordinatorAgent, SecurityGuardrailPlugin, parse_infrastructure_manifest

def test_single_zone_manifest_fails_compliance():
    """Evaluates that a zonal database correctly triggers Rule 1 failure."""
    manifest = """
    resource "google_sql_database_instance" "test" {
      availability_type = "ZONAL"
      backup_configuration { enabled = true }
    }
    """
    coordinator = TAMCoordinatorAgent(session_id="test-session-001")
    result = coordinator.run_audit(manifest, human_approved=True)
    assert result["overall_status"] == "FAIL"
    fsi_1 = next(e for e in result["details"]["evaluations"] if e["rule_id"] == "FSI-RULE-01")
    assert fsi_1["status"] == "FAIL"

def test_regional_manifest_passes_rule_one():
    """Evaluates that a regional database passes High Availability."""
    manifest = """
    resource "google_sql_database_instance" "test" {
      availability_type = "REGIONAL"
      backup_configuration { enabled = true }
      encryption_key_name = "projects/p/locations/l/keyRings/r/cryptoKeys/k"
    }
    """
    coordinator = TAMCoordinatorAgent(session_id="test-session-002")
    result = coordinator.run_audit(manifest, human_approved=True)
    assert result["overall_status"] == "PASS"

def test_security_guardrail_blocks_destructive_injection():
    """Evaluates that security policy plugin blocks malicious injections."""
    guardrail = SecurityGuardrailPlugin()
    assert guardrail.validate_input("DROP TABLE customer_records;") is False
    assert guardrail.validate_input("valid terraform manifest") is True

def test_hitl_hook_pauses_when_unapproved():
    """Evaluates that Human-In-The-Loop gate halts release if unapproved."""
    manifest = 'resource "google_sql_database_instance" "test" { availability_type = "ZONAL" }'
    coordinator = TAMCoordinatorAgent(session_id="test-session-003")
    result = coordinator.run_audit(manifest, human_approved=False)
    assert result["status"] == "PENDING_APPROVAL"

if __name__ == "__main__":
    pytest.main(["-v", "test_eval.py"])
