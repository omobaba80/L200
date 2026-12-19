import os
import vertexai
from vertexai.preview import reasoning_engines

# Target configurations configured specifically for Kenny Noah (TAM)
PROJECT_ID = "kenny-test-467319"
REGION = "europe-west2"

# Initialize Google Vertex AI SDK
vertexai.init(project=PROJECT_ID, location=REGION)

class ConfigParserAgent:
    """Subagent A: Extracts structural JSON details from raw infrastructure text."""
    def query(self, config_text: str) -> str:
        """Parses complex raw configuration/manifest text and extracts structural details."""
        prompt = f"""
        You are a Cloud Infrastructure Parser. Parse the following configuration manifest.
        Extract and return a clean JSON summary of:
        1. Databases (Type, Region, Availability/Replication status).
        2. Encryption (Whether CMEK / KMS or default Google keys are used).
        3. Backup schedule configuration.

        Raw config:
        {config_text}
        """
        # Strategic Model Routing: Use lightweight Flash for fast extraction
        model = reasoning_engines.LangchainAgent(model="gemini-1.5-flash")
        return model.query(input=prompt)


class ComplianceAuditorAgent:
    """Subagent B: Audits configuration against strict FSI resilience rules."""
    def query(self, parsed_config: str) -> str:
        """Audits a parsed configuration against strict financial sector regulatory rules (DORA & regional resilience)."""
        prompt = f"""
        You are an FSI Compliance Auditor. Analyze this parsed infrastructure configuration:
        {parsed_config}

        Audit against these strict FSI rules:
        - RULE 1: All databases must have Regional or Multi-Regional replication active. (Fail if Availability is Single-zone / ZONAL).
        - RULE 2: Encryption must utilize Customer-Managed Encryption Keys (CMEK). (Fail if Default/KMS is missing).
        - RULE 3: Backups must be scheduled daily.

        Generate a structured PASS/FAIL result for each rule with remediation notes.
        """
        # Strategic Model Routing: Use Gemini Pro for advanced compliance reasoning
        model = reasoning_engines.LangchainAgent(model="gemini-1.5-pro")
        return model.query(input=prompt)


class TAMComplianceCoordinator:
    """Coordinator Agent: Orchestrates the parser and auditor subagents."""
    def __init__(self):
        self.parser = ConfigParserAgent()
        self.auditor = ComplianceAuditorAgent()

    def query(self, raw_infra_config: str) -> str:
        """Entry point for the TAM. Orchestrates subagents and generates the final client report."""
        print("\n[Coordinator] Step 1: Routing raw manifest to Config Parser Subagent...")
        parsed_data = self.parser.query(raw_infra_config)
        
        print("[Coordinator] Step 2: Routing extracted configuration to Compliance Auditor Subagent...")
        audit_results = self.auditor.query(parsed_data)
        
        print("[Coordinator] Step 3: Synthesizing final customer-facing Compliance Audit Report...")
        final_report_prompt = f"""
        You are a Principal Technical Account Manager (TAM) for enterprise financial services.
        Based on the technical audit results below, write a professional Monthly Business Review (MBR) Summary for your client.
        
        Technical Audit Results:
        {audit_results}
        
        Format beautifully in Markdown, highlighting key action items for their engineering team.
        """
        model = reasoning_engines.LangchainAgent(model="gemini-1.5-pro")
        return model.query(input=final_report_prompt)


if __name__ == "__main__":
    print("="*60)
    print("RUNNING AUTOMATED TEST AUDIT ON SYNTHETIC FSI MANIFEST")
    print("="*60)

    synthetic_manifest = """
    resource "google_sql_database_instance" "fsi_db" {
      name             = "production-fsi-payments"
      database_version = "POSTGRES_15"
      region           = "europe-west2"
      settings {
        tier              = "db-custom-2-7680"
        availability_type = "ZONAL" # Single-zone deployment (violates FSI Rule 1)
        backup_configuration {
          enabled    = true
          start_time = "02:00" # Daily backups active
        }
      }
    }
    """

    coordinator = TAMComplianceCoordinator()
    report = coordinator.query(synthetic_manifest)

    print("\n" + "="*20 + " FINAL TAM AUDIT REPORT " + "="*20)
    print(report)
    print("="*64)
