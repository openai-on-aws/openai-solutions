#!/usr/bin/env python3
"""Render and validate shared discovery/code report tables. No cloud or model calls."""
import argparse
import json
from pathlib import Path
import re
import report_format
import evaluate_routes

HEADINGS = (
    "Decision and target-model recommendations",
    "Scope, evidence and execution provenance",
    "Workload and route inventory",
    "Source AI contracts",
    "Bedrock feature mapping and API migration",
    "Azure-to-AWS service mapping",
    "Unified architecture and data flows",
    "Deployment implementation and gaps",
    "Validation, readiness and next actions",
)
SECTIONS = {"scope": 1, "routes": 2, "orchestrations": 4, "service_mappings": 5, "blockers": 7}
EVIDENCE_KINDS = {"user_description", "repository", "cloud_inventory", "official_documentation",
                  "assumption", "validation"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def strings(value):
    return (isinstance(value, list) and all(text(x) for x in value)
            and len(value) == len(set(value)))


def fields(obj, names, context):
    require(all(text(obj.get(k)) for k in names), context + ": missing substantive fields")


def local(root, name):
    require(text(name) and not Path(name).is_absolute() and ".." not in Path(name).parts,
            "Unsafe report artifact path")
    path = (root / name).resolve()
    require(path.is_relative_to(root.resolve()) and path.is_file(), "Missing/escaped report artifact: " + name)
    return path


def load(path):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            require(key not in obj, "Duplicate JSON field: " + key)
            obj[key] = value
        return obj
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)


def index(items, name):
    require(isinstance(items, list), "Missing report collection: " + name)
    result = {}
    for item in items:
        require(isinstance(item, dict) and text(item.get("id")), name + ": missing ID")
        require(item["id"] not in result, name + ": duplicate ID")
        result[item["id"]] = item
    return result


def references(obj, field, valid, context, nonempty=False):
    values = obj.get(field)
    require(strings(values) and (values or not nonempty), context + ": missing " + field)
    require(set(values) <= set(valid), context + ": unknown " + field + " reference")
    return values


def evaluate(root, entry, historical):
    registry_path = local(root, entry.get("registry"))
    registry = load(registry_path)
    evaluate_routes.validate_registry(registry, registry_path.parent)
    requirements = load(local(root, entry.get("requirements")))
    saved = load(local(root, entry.get("evaluation")))
    actual = evaluate_routes.evaluate(registry, requirements, saved["evaluated_at"])
    require(saved == actual, "Edited or unreproducible route evaluation")
    if not historical:
        current = evaluate_routes.evaluate(registry, requirements)
        require(saved["evaluated_at"] <= current["evaluated_at"], "Future-dated route evaluation")
        require(current["results"] == actual["results"], "Stale route evidence; refresh or use historical replay")
    selected = entry.get("selected_candidate_id")
    require(selected is None or text(selected), "Invalid selected candidate")
    candidate = next((x for x in actual["results"] if x["route_id"] == selected), None)
    require(selected is None or candidate is not None, "Selected candidate missing from evaluation")
    status = candidate["status"] if candidate else (
        "NO" if actual["results"] and all(x["status"] == "NO" for x in actual["results"]) else "VERIFY")
    return {"status": status, "candidate": candidate, "summary": actual["summary"]}


def validate(root, data, assessment=None, package=False, historical=False):
    root = Path(root)
    require(data.get("contract") == "migration-report-v1", "Unsupported shared report contract")
    revision = data.get("report_revision", 1)
    require(type(revision) is int and revision in {1, 2}, "Unsupported report revision")
    if revision == 1:
        require("requirements" not in data and not any(
            "aws_plan" in b or "requirement_ids" in b for b in data.get("blockers", []) if isinstance(b, dict)),
            "Requirement-linked gap plans require report_revision 2")
    mode = data.get("mode")
    require(mode in {"discovery", "code_assessment"}, "Invalid report mode")
    fields(data, ("scope", "limitations"), "report")
    if mode == "discovery":
        require(data.get("source_commit") is None, "Discovery must not invent a repository commit")
    else:
        if assessment is None:
            assessment = load(local(root, "assessment-contract.json"))
        require(assessment.get("assessment_revision", 1) >= 3, "Shared code reports require assessment revision 3")
        require(data.get("source_commit") == assessment.get("source_commit"), "Shared/source commit mismatch")
    collections = {name: index(data.get(name), name) for name in
                   ("evidence", "workloads", "routes", "blockers", "orchestrations", "service_mappings")}
    evidence, workloads, routes, blockers, orchestrations, mappings = (
        collections[x] for x in ("evidence", "workloads", "routes", "blockers", "orchestrations", "service_mappings"))
    require(evidence, "Save the supplied summary or other report evidence")
    reasons = data.get("empty_reasons", {})
    require(isinstance(reasons, dict), "Invalid empty_reasons")
    for name in ("workloads", "routes", "blockers", "orchestrations", "service_mappings"):
        if not collections[name]:
            require(text(reasons.get(name)), "Explain the empty report section: " + name)
    for ident, item in evidence.items():
        fields(item, ("description",), ident)
        require(item.get("kind") in EVIDENCE_KINDS, ident + ": invalid evidence kind")
        local(root, item.get("path"))
        require(mode != "discovery" or item["kind"] != "repository",
                "Discovery cannot claim repository inspection; use supplied-description evidence")
    def refs(item, name="evidence", nonempty=True):
        return references(item, name, evidence, item["id"], nonempty)
    for ident, item in workloads.items():
        fields(item, ("name", "description"), ident)
        require(item.get("scope_status") in {"confirmed", "conditional", "excluded"}, ident + ": invalid scope status")
        refs(item)
    outcomes = {}
    for ident, route in routes.items():
        fields(route, ("source_interface", "purpose", "rationale"), ident)
        require(route.get("workload_id") in workloads, ident + ": unknown workload")
        require(workloads[route["workload_id"]]["scope_status"] != "excluded", ident + ": route belongs to excluded workload")
        require(type(route.get("ai")) is bool, ident + ": ai must be boolean")
        refs(route)
        if route["ai"]:
            entry = route.get("evaluation")
            if entry is None:
                require(text(route.get("not_run_reason")), ident + ": AI route needs evaluation or an explicit reason")
                outcomes[ident] = {"status": "VERIFY", "candidate": None, "summary": {}}
            else:
                require(isinstance(entry, dict) and not text(route.get("not_run_reason")),
                        ident + ": contradictory evaluation disposition")
                outcomes[ident] = evaluate(root, entry, historical)
        else:
            require(route.get("evaluation") is None, ident + ": non-AI route cannot select a model")
            outcomes[ident] = {"status": "NOT_APPLICABLE", "candidate": None, "summary": {}}
    for ident, item in mappings.items():
        fields(item, ("source_service", "target_service", "rationale"), ident)
        references(item, "workload_ids", workloads, ident, True)
        references(item, "route_ids", routes, ident)
        references(item, "dependencies", mappings, ident)
        require(ident not in item["dependencies"], ident + ": self dependency")
        require(item.get("pattern") in {"rehost", "replatform", "refactor", "replace", "retain", "retire", "unresolved"},
                ident + ": invalid migration pattern")
        require(item.get("decision") in {"confirmed", "recommended", "conditional", "unresolved"}, ident + ": invalid service decision")
        require(item.get("source_evidence_state") in {"reported", "repository_inferred", "cloud_confirmed", "not_reported", "not_applicable"},
                ident + ": missing service evidence state")
        refs(item)
        require(strings(item.get("required_changes")) and item["required_changes"], ident + ": missing required changes")
        if item["source_evidence_state"] == "cloud_confirmed":
            require(any(evidence[e]["kind"] == "cloud_inventory" for e in item["evidence"]),
                    ident + ": deployed Azure service needs cloud inventory evidence")
        if item["source_evidence_state"] == "repository_inferred":
            require(mode == "code_assessment" and any(evidence[e]["kind"] == "repository" for e in item["evidence"]),
                    ident + ": repository inference needs repository evidence")
    for ident, item in blockers.items():
        fields(item, ("finding", "impact", "owner", "resolution"), ident)
        require(item.get("kind") in {"incompatibility", "missing_information", "implementation", "conflict"}, ident + ": invalid gap kind")
        require(item.get("priority") in {"high", "medium", "low"}, ident + ": invalid priority")
        require(item.get("status") in {"open", "deferred", "resolved"}, ident + ": invalid blocker status")
        references(item, "route_ids", routes, ident)
        references(item, "service_mapping_ids", mappings, ident)
        require(item["route_ids"] or item["service_mapping_ids"], ident + ": gap needs an affected route or service")
        require(strings(item.get("blocks")) and set(item["blocks"]) <= {"route_selection", "implementation", "validation", "cutover"},
                ident + ": invalid blocked stages")
        require(strings(item.get("required_tests")) and item["required_tests"], ident + ": missing acceptance tests")
        refs(item)
        if item["status"] == "resolved":
            refs(item, "resolution_evidence")
    for ident, item in orchestrations.items():
        fields(item, ("name", "state", "permissions", "failure_handling", "behavior_difference"), ident)
        require(item.get("origin") in {"existing", "proposed"}, ident + ": missing orchestration origin")
        require(item.get("acceptance") in {"proposed", "accepted", "rejected", "not_required"}, ident + ": invalid acceptance")
        require(item["origin"] == "existing" or item["acceptance"] != "not_required", ident + ": proposed redesign needs an acceptance disposition")
        require(item.get("implementation_status") in {"design_only", "implemented", "verified", "blocked"},
                ident + ": invalid implementation status")
        references(item, "route_ids", routes, ident)
        references(item, "service_mapping_ids", mappings, ident)
        references(item, "blocker_ids", blockers, ident)
        require(item["route_ids"] or item["service_mapping_ids"], ident + ": orchestration needs an affected route or service")
        for key in ("control_flow", "required_tests"):
            require(strings(item.get(key)) and item[key], ident + ": missing " + key)
        refs(item)
        if item["acceptance"] == "accepted":
            refs(item, "acceptance_evidence")
        if item["implementation_status"] in {"implemented", "verified"}:
            require(item["origin"] == "existing" or item["acceptance"] == "accepted",
                    ident + ": implementation of proposed redesign needs accepted design")
            require(strings(item.get("implementation_paths")) and item["implementation_paths"], ident + ": missing implementation paths")
            for path in item["implementation_paths"]:
                local(root, path)
        if item["implementation_status"] == "verified":
            refs(item, "validation_evidence")
    for ident, outcome in outcomes.items():
        if outcome["status"] in {"NO", "VERIFY"}:
            require(any(ident in b["route_ids"] and b["status"] != "resolved" for b in blockers.values()),
                    ident + ": blocked/unresolved route missing from central gap register")
        if outcome["status"] == "ORCHESTRATED":
            require(any(ident in o["route_ids"] and o["acceptance"] == "accepted"
                        and o["implementation_status"] != "blocked" for o in orchestrations.values()),
                    ident + ": ORCHESTRATED evaluation needs an accepted orchestration design")
    if revision == 2:
        validate_gap_plans(root, data, collections)
    for item in index(data.get("source_artifacts", []), "source_artifacts").values():
        fields(item, ("origin", "revision", "inspected_scope", "omissions"), item["id"])
        refs(item)
        if item.get("sha256") is not None:
            require(re.fullmatch(r"[a-f0-9]{64}", item["sha256"]), "Invalid source artifact hash")
    if mode == "code_assessment":
        code_routes = {r["id"]: r for r in assessment["routes"]}
        require(set(code_routes) == set(routes), "Shared routes must cover every code-assessment route")
        compatibility = load(local(root, "compatibility/index.json")) if any(r["ai"] for r in routes.values()) else []
        entries = {x["ai_role_id"]: x for x in compatibility}
        gap_refs = set()
        code_gaps = {}
        orchestration_refs = set()
        for ident, route in code_routes.items():
            require(routes[ident]["ai"] == (route["kind"] == "ai_call"), "Shared AI classification differs")
            if not routes[ident]["ai"]:
                continue
            entry = routes[ident].get("evaluation")
            expected_entry = entries.get(ident, {})
            if entry:
                require(all(entry.get(k) == expected_entry.get(k) for k in ("registry", "requirements", "evaluation")),
                        "Shared compatibility artifacts differ from code assessment")
                require(entry.get("selected_candidate_id") == route["route_selection"].get("selected_candidate_id"),
                        "Shared selected candidate differs from code assessment")
            else:
                require(assessment["evidence_policy"] == "repository_only"
                        and routes[ident].get("not_run_reason") == expected_entry.get("not_run_reason"),
                        "Unevaluated code AI route needs the recorded repository-only exception")
            for gap in route["gaps"]:
                ref = ident + ":" + gap["id"]
                gap_refs.add(ref)
                code_gaps[ref] = gap
                if gap["kind"] == "orchestration":
                    orchestration_refs.add(ref)
        for collection, expected in [(blockers, gap_refs), (orchestrations, orchestration_refs)]:
            actual = set()
            for item in collection.values():
                links = item.get("assessment_gap_refs", [])
                require(strings(links) and set(links) <= gap_refs, "Unknown code gap reference")
                actual.update(links)
            require(expected <= actual, "Code gaps missing from shared gap/orchestration register")
        if revision == 2:
            for gap in blockers.values():
                plan = gap["aws_plan"]
                if plan["implementation_status"] in {"implemented", "verified"}:
                    allowed = ({"verified"} if plan["implementation_status"] == "verified"
                               else {"implemented", "verified"})
                    require(all(code_gaps[ref]["implementation_status"] in allowed
                                for ref in gap.get("assessment_gap_refs", [])),
                            gap["id"] + ": plan cannot outrun its code-gap implementation")
        if package:
            canonical = {m["id"]: m for m in load(local(root, "service-mapping.json"))["entries"]}
            require(set(canonical) == set(mappings), "Shared/deployment service mapping IDs differ")
            for ident, item in canonical.items():
                require(all(mappings[ident].get(k) == item[k] for k in
                            ("source_service", "target_service", "pattern", "decision", "rationale", "required_changes")),
                        "Shared/deployment service mappings differ")
    return outcomes


def validate_gap_plans(root, data, collections):
    """Validate declared applicability, not the truth or completeness of source discovery."""
    requirements = index(data.get("requirements"), "requirements")
    evidence, routes, mappings, blockers, orchestrations = (
        collections[k] for k in ("evidence", "routes", "service_mappings", "blockers", "orchestrations"))
    if not requirements:
        require(text(data.get("empty_reasons", {}).get("requirements")),
                "Explain the empty requirements collection")
    for ident, req in requirements.items():
        fields(req, ("description",), ident)
        require(req.get("status") in {"confirmed", "unresolved", "excluded"}, ident + ": invalid requirement status")
        require(req.get("basis") in {"user_requirement", "source_behavior", "assumption"},
                ident + ": invalid requirement basis")
        references(req, "route_ids", routes, ident)
        references(req, "service_mapping_ids", mappings, ident)
        require(req["route_ids"] or req["service_mapping_ids"], ident + ": requirement needs an affected route or service")
        refs = references(req, "evidence", evidence, ident, True)
        if req["status"] == "confirmed":
            expected = {"user_requirement": "user_description", "source_behavior": "repository"}.get(req["basis"])
            require(expected and any(evidence[e]["kind"] == expected for e in refs),
                    ident + ": confirmed requirement needs user or inspected-code evidence")
    for ident, gap in blockers.items():
        refs = references(gap, "requirement_ids", requirements, ident, True)
        require(all(requirements[r]["status"] != "excluded" for r in refs),
                ident + ": excluded requirement cannot justify a gap")
        required_routes = set().union(*(set(requirements[r]["route_ids"]) for r in refs))
        required_services = set().union(*(set(requirements[r]["service_mapping_ids"]) for r in refs))
        require(set(gap["route_ids"]) <= required_routes and set(gap["service_mapping_ids"]) <= required_services,
                ident + ": gap scope is not covered by its requirements")
        plan = gap.get("aws_plan")
        require(isinstance(plan, dict), ident + ": missing AWS implementation or investigation plan")
        kind = plan.get("kind")
        require(kind in {"implementation", "investigation"}, ident + ": invalid gap plan kind")
        require(strings(plan.get("steps")) and plan["steps"], ident + ": plan needs ordered steps")
        dependencies = references(plan, "depends_on", blockers, ident)
        require(ident not in dependencies, ident + ": gap cannot depend on itself")
        linked = references(plan, "orchestration_ids", orchestrations, ident)
        require(all(ident in orchestrations[o]["blocker_ids"] for o in linked),
                ident + ": orchestration must link back to this gap")
        status = plan.get("implementation_status")
        require(status in {"design_only", "implemented", "verified", "blocked"}, ident + ": invalid plan status")
        if kind == "investigation":
            require(status in {"design_only", "blocked"}, ident + ": investigation cannot claim implementation")
            require(strings(plan.get("evidence_needed")) and plan["evidence_needed"],
                    ident + ": investigation needs evidence to collect")
            require(not plan.get("options") and plan.get("selected_option_id") is None,
                    ident + ": investigation must not prescribe an AWS implementation")
            require(not any(k in plan for k in (
                "application_changes", "infrastructure_changes", "data_changes", "permissions",
                "operations", "failure_handling", "cutover", "rollback", "cost_and_effort",
                "implementation_paths", "validation_evidence")),
                ident + ": investigation must not contain assumed implementation details")
            continue
        require(all(requirements[r]["status"] == "confirmed" for r in refs)
                and gap["kind"] != "missing_information",
                ident + ": unresolved requirements need investigation, not implementation")
        fields(plan, ("selection_reason", "application_changes", "infrastructure_changes", "data_changes",
                      "permissions", "operations", "failure_handling", "cutover", "rollback", "cost_and_effort"), ident)
        options = index(plan.get("options"), ident + " AWS options")
        require(options, ident + ": implementation plan needs applicable AWS options")
        for option_id, option in options.items():
            fields(option, ("approach", "tradeoffs", "verification_notes"), option_id)
            require(strings(option.get("aws_services")) and option["aws_services"],
                    option_id + ": specify candidate AWS services")
            mapped = references(option, "service_mapping_ids", mappings, option_id, True)
            require(set(mapped) <= set(gap["service_mapping_ids"]), option_id + ": option maps outside the gap")
            source_refs = references(option, "evidence", evidence, option_id, True)
            require(option.get("verification") in {"documented", "unverified"}, option_id + ": invalid verification")
            if option["verification"] == "documented":
                require(any(evidence[e]["kind"] == "official_documentation" for e in source_refs),
                        option_id + ": documented option needs official evidence")
        selected = plan.get("selected_option_id")
        require(selected is None or selected in options, ident + ": unknown selected AWS option")
        if status in {"implemented", "verified"}:
            require(selected is not None, ident + ": implemented plan needs a selected option")
            references(plan, "acceptance_evidence", evidence, ident, True)
            require(strings(plan.get("implementation_paths")) and plan["implementation_paths"],
                    ident + ": implemented plan needs implementation paths")
            for name in plan["implementation_paths"]:
                local(root, name)
            require(all(orchestrations[o]["implementation_status"] in {"implemented", "verified"} for o in linked),
                    ident + ": plan cannot outrun its orchestration implementation")
        if status == "verified":
            require(options[selected]["verification"] == "documented", ident + ": verified plan needs documented option")
            refs = references(plan, "validation_evidence", evidence, ident, True)
            require(any(evidence[e]["kind"] == "validation" for e in refs),
                    ident + ": verified plan needs validation evidence")
            require(all(orchestrations[o]["implementation_status"] == "verified" for o in linked),
                    ident + ": plan cannot outrun its orchestration validation")
    for ident, orchestration in orchestrations.items():
        if orchestration["origin"] == "proposed":
            require(orchestration["blocker_ids"] and all(
                blockers[b]["aws_plan"]["kind"] == "implementation"
                and ident in blockers[b]["aws_plan"]["orchestration_ids"]
                for b in orchestration["blocker_ids"]),
                ident + ": proposed orchestration needs a requirement-linked implementation gap")
    visiting, visited = set(), set()
    def visit(ident):
        require(ident not in visiting, "Cyclic gap plan dependencies")
        if ident in visited:
            return
        visiting.add(ident)
        for parent in blockers[ident]["aws_plan"]["depends_on"]:
            visit(parent)
        visiting.remove(ident)
        visited.add(ident)
    for ident in blockers:
        visit(ident)
    if data["mode"] == "code_assessment":
        validate_architecture(root, data["source_commit"])


def validate_architecture(root, commit):
    import render_architecture
    graph = load(local(root, "architecture/architecture.json"))
    require(graph.get("source_commit") == commit, "Architecture/source commit mismatch")
    visible = [n for n in graph.get("nodes", []) if n.get("visible", True) and n.get("kind") == "service"]
    require(any(n.get("cloud") in {"azure", "external"} for n in visible)
            and any(n.get("cloud") == "aws" for n in visible),
            "Code report architecture must show source and target services")
    svg, drawio = render_architecture.render(graph)
    for name, expected in [("migration-deployment-architecture.svg", svg),
                           ("migration-deployment-architecture.drawio", drawio)]:
        require(local(root, "architecture/" + name).read_bytes() == expected,
                "Architecture rendering differs from its graph: " + name)


def cell(value):
    if isinstance(value, list):
        value = "; ".join(str(x) for x in value)
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "&#124;").replace("\n", "<br>")


def table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
                     + ["| " + " | ".join(cell(c) for c in row) + " |" for row in rows])


def blocks(data, outcomes):
    reasons = data.get("empty_reasons", {})
    scope = f"Mode: {data['mode']}. Scope: {cell(data['scope'])}.\n\nLimitations: {cell(data['limitations'])}\n\n"
    scope += table(("Workload", "Scope status", "Description", "Evidence"),
                   [(w["id"] + " / " + w["name"], w["scope_status"], w["description"], w["evidence"]) for w in data["workloads"]]) if data["workloads"] else cell(reasons["workloads"])
    scope += "\n\n" + table(("Evidence ID", "Basis", "Description", "Saved artifact"),
                           [(e["id"], e["kind"], e["description"], e["path"]) for e in data["evidence"]])
    if data.get("source_artifacts"):
        scope += "\n\n" + table(("Source artifact", "Origin / revision", "Hash", "Inspected scope / omissions"),
                               [(a["id"], a["origin"] + " / " + a["revision"], a.get("sha256") or "Not established",
                                 a["inspected_scope"] + " / " + a["omissions"]) for a in data["source_artifacts"]])
    if data.get("report_revision", 1) >= 2:
        scope += "\n\n### Requirement applicability\n\n"
        scope += table(("Requirement", "Status / basis", "Affected routes / services", "Evidence"),
                       [(r["id"] + " / " + r["description"], r["status"] + " / " + r["basis"],
                         r["route_ids"] + r["service_mapping_ids"], r["evidence"]) for r in data["requirements"]]
                       ) if data["requirements"] else cell(data["empty_reasons"]["requirements"])
    route_rows = []
    for r in data["routes"]:
        outcome = outcomes[r["id"]]
        c = outcome["candidate"]
        target = "No selected candidate"
        if c:
            x = c["route"]
            target = " / ".join(x[k] for k in ("model_name", "model_id", "endpoint", "api", "region", "processing_geography"))
            target += " / " + x["base_url"] + " / path " + x["inference_path"]
        if not r["ai"]:
            target = "Non-AI route; no Bedrock model"
        route_rows.append((r["id"] + " / " + r["workload_id"], r["source_interface"], target, outcome["status"],
                           r["rationale"], outcome["summary"], r["evidence"]))
    bodies = {
        "scope": scope,
        "routes": table(("Route / workload", "Source interface", "Selected target configuration", "Compatibility", "Rationale", "Candidate counts", "Evidence"), route_rows),
        "blockers": "### Central gap and blocker register\n\n" + table(
            ("ID / finding", "Affected routes / services", "Kind / priority / status", "Impact / blocked stages", "Owner / resolution", "Acceptance tests", "Evidence"),
            [(b["id"] + " / " + b["finding"], b["route_ids"] + b["service_mapping_ids"],
              b["kind"] + " / " + b["priority"] + " / " + b["status"], b["impact"] + " / " + ", ".join(b["blocks"]),
              b["owner"] + " / " + b["resolution"], b["required_tests"], b["evidence"]) for b in data["blockers"]]),
        "orchestrations": "### Existing and proposed orchestration\n\n" + table(
            ("ID / name", "Routes / services / gaps", "Control flow", "State / permissions", "Failures / behavior changes", "Origin / acceptance / implementation", "Required tests"),
            [(o["id"] + " / " + o["name"], o["route_ids"] + o["service_mapping_ids"] + o["blocker_ids"], o["control_flow"],
              o["state"] + " / " + o["permissions"], o["failure_handling"] + " / " + o["behavior_difference"],
              o["origin"] + " / " + o["acceptance"] + " / " + o["implementation_status"], o["required_tests"]) for o in data["orchestrations"]]),
        "service_mappings": table(
            ("ID / workloads / routes", "Azure source / evidence state", "AWS target", "Pattern / decision", "Rationale", "Changes / dependencies", "Evidence"),
            [(m["id"] + " / " + ", ".join(m["workload_ids"] + m["route_ids"]), m["source_service"] + " / " + m["source_evidence_state"],
              m["target_service"], m["pattern"] + " / " + m["decision"], m["rationale"], m["required_changes"] + m["dependencies"], m["evidence"]) for m in data["service_mappings"]]),
    }
    for name in ("routes", "blockers", "orchestrations", "service_mappings"):
        if not data[name]:
            bodies[name] = "No entries: " + cell(reasons[name])
    if data.get("report_revision", 1) >= 2:
        for gap in data["blockers"]:
            bodies["blockers"] += "\n\n" + gap_plan_block(gap)
    return bodies


def gap_plan_block(gap):
    plan = gap["aws_plan"]
    heading = "AWS implementation plan" if plan["kind"] == "implementation" else "Clarification or investigation"
    body = "### " + heading + ": " + cell(gap["id"]) + "\n\n"
    rows = [("Gap / impact", gap["finding"] + " / " + gap["impact"]),
            ("Requirement / evidence", gap["requirement_ids"] + gap["evidence"]),
            ("Owner / status", gap["owner"] + " / " + plan["implementation_status"]),
            ("Resolution", gap["resolution"]),
            ("Depends on gaps", plan["depends_on"] or "None recorded"),
            ("Orchestration IDs (section 5)", plan["orchestration_ids"] or "No orchestration required")]
    if gap.get("assessment_gap_refs"):
        rows.append(("Code gap references", gap["assessment_gap_refs"]))
    if plan["kind"] == "implementation":
        rows += [("Recommended option", plan.get("selected_option_id") or "Unresolved"),
                 ("Selection rationale", plan["selection_reason"])]
    else:
        rows.append(("Evidence needed", plan["evidence_needed"]))
    body += table(("Plan item", "Detail"), rows)
    if plan["kind"] == "implementation":
        body += "\n\n" + table(("AWS option", "Services / mapping IDs", "Approach", "Tradeoffs", "Evidence state"),
            [(o["id"], o["aws_services"] + o["service_mapping_ids"], o["approach"], o["tradeoffs"],
              o["verification"] + ": " + o["verification_notes"] + " / " + ", ".join(o["evidence"]))
             for o in plan["options"]])
    body += "\n\n" + table(("Step", "Action"), [(i, action) for i, action in enumerate(plan["steps"], 1)])
    if plan["kind"] == "implementation":
        body += "\n\n" + table(("Implementation area", "Required work"), [
            (label, plan[key]) for label, key in (
                ("Application", "application_changes"), ("Infrastructure", "infrastructure_changes"),
                ("Data migration", "data_changes"), ("Permissions", "permissions"),
                ("Operations", "operations"), ("Failure handling", "failure_handling"),
                ("Cost and effort", "cost_and_effort"), ("Cutover", "cutover"), ("Rollback", "rollback"))])
    body += "\n\n" + table(("Acceptance criteria",), [(x,) for x in gap["required_tests"]])
    return body


def sections(report):
    return report_format.sections(report, HEADINGS, "report")


def render_report(report, data, outcomes):
    result = report_format.insert_blocks(report, blocks(data, outcomes), SECTIONS, "report", HEADINGS)
    if data.get("report_revision", 1) >= 2 and data["mode"] == "code_assessment":
        start, end = sections(result)[6]
        content = result[start:end]
        svg = "architecture/migration-deployment-architecture.svg"
        drawio = "architecture/migration-deployment-architecture.drawio"
        if report_format.is_html(result):
            from html.parser import HTMLParser
            class ArchitectureLinks(HTMLParser):
                def __init__(self):
                    super().__init__()
                    self.image = False
                    self.editable = False
                def handle_starttag(self, tag, attrs):
                    attrs = dict(attrs)
                    if tag == "img" and attrs.get("src") == svg and text(attrs.get("alt")):
                        self.image = True
                    if tag == "a" and attrs.get("href") == drawio:
                        self.editable = True
            links = ArchitectureLinks()
            links.feed(content)
            require(links.image and links.editable,
                    "Code report section 7 must display the source/target SVG and link editable Draw.io")
        else:
            require(re.search(r"!\[[^\]]+\]\(" + re.escape(svg) + r"\)", content)
                    and re.search(r"(?<!!)\[[^\]]+\]\(" + re.escape(drawio) + r"\)", content),
                    "Code report section 7 must display the source/target SVG and link editable Draw.io")
    return result


def audit(root, render=False, historical=False):
    root = Path(root)
    data = load(local(root, "report-contract.json"))
    outcomes = validate(root, data, historical=historical)
    path = report_format.report_path(root)
    report = path.read_text(encoding="utf-8")
    expected = render_report(report, data, outcomes)
    for start, end in sections(expected):
        require(report_format.substantive(expected, start, end),
                "Report sections need findings or a substantive not-applicable explanation")
    if render:
        path.write_text(expected, encoding="utf-8")
    require(render or report == expected, "Shared report tables missing/stale; render from report-contract.json")
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--historical", action="store_true", help="Replay saved dates; does not establish current support")
    args = parser.parse_args()
    audit(args.directory, args.render, args.historical)
    print("PASS: shared report sections, cross-references, gap coverage and saved evaluations.")
    print("Does not establish source completeness, genuine approvals, account access or runtime behavior.")
