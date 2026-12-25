"""Offline validation tests for Zillow Detail Scraper n8n workflows, Make blueprints, and JS Code nodes."""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
import unittest

REPO_DIR = pathlib.Path(__file__).resolve().parent.parent
SAMPLE_PATH = REPO_DIR / "examples" / "live-sample-response.json"
RAPIDAPI_URL = "https://zillow-detail-scraper1.p.rapidapi.com/"
RAPIDAPI_HOST = "zillow-detail-scraper1.p.rapidapi.com"


class TestZillowTemplates(unittest.TestCase):
    def test_n8n_workflows_valid_graph_and_rapidapi_headers(self) -> None:
        n8n_files = sorted((REPO_DIR / "workflows" / "n8n").glob("*.json"))
        self.assertEqual(len(n8n_files), 4)
        for path in n8n_files:
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertIn("name", data, msg=path.name)
            self.assertIn("nodes", data, msg=path.name)
            self.assertIn("connections", data, msg=path.name)
            node_names = {node["name"] for node in data["nodes"]}
            self.assertGreaterEqual(len(node_names), 4, msg=path.name)
            for src, conn_map in data["connections"].items():
                self.assertIn(src, node_names, msg=f"{path.name}: unknown source {src}")
                for branches in conn_map.values():
                    for branch in branches:
                        for edge in branch:
                            self.assertIn(edge["node"], node_names, msg=f"{path.name}: unknown target {edge['node']}")
            http_nodes = [n for n in data["nodes"] if n.get("type") == "n8n-nodes-base.httpRequest" and n["parameters"].get("url") == RAPIDAPI_URL]
            self.assertEqual(len(http_nodes), 1, msg=f"{path.name}: expected 1 RapidAPI HTTP node")
            headers = {h["name"]: h["value"] for h in http_nodes[0]["parameters"]["headerParameters"]["parameters"]}
            self.assertEqual(headers.get("X-RapidAPI-Host"), RAPIDAPI_HOST, msg=path.name)
            self.assertIn("RAPIDAPI_KEY", headers.get("X-RapidAPI-Key", ""), msg=path.name)

    def test_n8n_js_code_nodes_execute_against_live_sample(self) -> None:
        sample = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))
        self.assertIsInstance(sample, list)
        self.assertEqual(sample[0]["zpid"], "29503576")

        n8n_files = sorted((REPO_DIR / "workflows" / "n8n").glob("*.json"))
        executed = 0
        for path in n8n_files:
            data = json.loads(path.read_text(encoding="utf-8"))
            for node in data["nodes"]:
                if node.get("type") != "n8n-nodes-base.code":
                    continue
                if "Build Home Batch" in node["name"]:
                    continue
                js_code = node["parameters"]["jsCode"]
                harness = (
                    f"const sample = {json.dumps(sample)};\n"
                    "const $input = { all: () => sample.map((row) => ({ json: row })), first: () => ({ json: sample[0] }) };\n"
                    f"const out = (() => {{ {js_code} }})();\n"
                    "if (!Array.isArray(out) || out.length < 1) throw new Error('Expected >=1 output item');\n"
                    "console.log(JSON.stringify(out[0].json));\n"
                )
                proc = subprocess.run(["node", "-e", harness], capture_output=True, text=True, check=False)
                self.assertEqual(proc.returncode, 0, msg=f"{path.name} / {node['name']}: {proc.stderr}")
                parsed = json.loads(proc.stdout.strip())
                self.assertEqual(parsed.get("zpid"), "29503576", msg=f"{path.name} / {node['name']}")
                executed += 1
        self.assertEqual(executed, 4)

    def test_make_blueprints_valid_structure(self) -> None:
        make_files = sorted((REPO_DIR / "workflows" / "make").glob("*.blueprint.json"))
        self.assertEqual(len(make_files), 4)
        for path in make_files:
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertIn("name", data, msg=path.name)
            self.assertIn("flow", data, msg=path.name)
            self.assertGreaterEqual(len(data["flow"]), 3, msg=path.name)
            self.assertIn("metadata", data, msg=path.name)
            rapid_modules = [m for m in data["flow"] if m.get("mapper", {}).get("url") == RAPIDAPI_URL]
            self.assertEqual(len(rapid_modules), 1, msg=f"{path.name}: expected 1 RapidAPI module")

    def test_schema_jsonld_valid(self) -> None:
        schema = json.loads((REPO_DIR / "schema.jsonld").read_text(encoding="utf-8"))
        self.assertEqual(schema["@context"], "https://schema.org")
        types = {node["@type"] for node in schema["@graph"]}
        self.assertEqual(types, {"SoftwareSourceCode", "SoftwareApplication"})

    def test_no_hardcoded_secrets(self) -> None:
        secret_pattern = re.compile(r"(?:ghp|gho|apify_api|sk_live|re_live)_[A-Za-z0-9]{12,}|[a-f0-9]{32}msh[a-f0-9]{10,}")
        for path in REPO_DIR.rglob("*"):
            if path.is_file() and ".git" not in path.parts and path.resolve() != pathlib.Path(__file__).resolve():
                text = path.read_text(encoding="utf-8", errors="ignore")
                self.assertIsNone(secret_pattern.search(text), msg=f"Secret-like token found in {path}")


if __name__ == "__main__":
    unittest.main()
