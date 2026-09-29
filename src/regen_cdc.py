"""Regenerate CDC and new_skills/new_plugins files from existing snapshots.

Uses semantic version sorting (tuple of ints) so that 1.1.78 < 1.1.84 < 1.1.87.
Run once to fix data produced by the old lexicographic-sort bug.
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).parent.parent / "data"
SKILL_PAT = re.compile(r"^skills_v([\d.]+)\.json$")
PLUGIN_PAT = re.compile(r"^plugins_v([\d.]+)\.json$")


def vk(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in re.findall(r"\d+", v))


def _skill_cdc(curr_items, prev_items):
    changes = []
    for name, obj in curr_items.items():
        if name not in prev_items:
            changes.append({"skill_name": name, "action": "NEW", "detail": None})
        else:
            prev = prev_items[name]
            if obj.get("description") != prev.get("description"):
                changes.append({"skill_name": name, "action": "MODIFIED", "detail": "description_changed"})
            elif obj.get("type") != prev.get("type"):
                changes.append({"skill_name": name, "action": "MODIFIED", "detail": "type_changed"})
    for name in prev_items:
        if name not in curr_items:
            changes.append({"skill_name": name, "action": "DELETED", "detail": None})
    return changes


def _plugin_cdc(curr_items, prev_items):
    changes = []
    for name, obj in curr_items.items():
        if name not in prev_items:
            changes.append({"plugin_name": name, "action": "NEW", "detail": None})
        else:
            prev = prev_items[name]
            diffs = []
            if obj.get("version") != prev.get("version"):
                diffs.append("version_changed")
            if obj.get("description") != prev.get("description"):
                diffs.append("description_changed")
            if obj.get("status") != prev.get("status"):
                diffs.append("status_changed")
            if obj.get("source") != prev.get("source"):
                diffs.append("source_changed")
            if obj.get("components") != prev.get("components"):
                diffs.append("components_changed")
            if diffs:
                changes.append({"plugin_name": name, "action": "MODIFIED", "detail": ", ".join(diffs)})
    for name in prev_items:
        if name not in curr_items:
            changes.append({"plugin_name": name, "action": "DELETED", "detail": None})
    return changes


def recompute(data_dir: Path, pat, items_key: str):
    snaps = []
    for f in data_dir.glob(f"{items_key}_v*.json"):
        m = pat.match(f.name)
        if m:
            snaps.append((m.group(1), f))
    snaps.sort(key=lambda x: vk(x[0]))

    if len(snaps) < 2:
        print(f"  <2 snapshots in {data_dir}, skipping")
        return

    is_skills = items_key == "skills"
    name_key = "skill_name" if is_skills else "plugin_name"
    new_prefix = "new_skills" if is_skills else "new_plugins"

    for i in range(1, len(snaps)):
        prev_ver, prev_path = snaps[i - 1]
        curr_ver, curr_path = snaps[i]

        with open(prev_path) as fp:
            prev_items = {s["name"]: s for s in json.load(fp).get(items_key, [])}
        with open(curr_path) as fp:
            curr_data = json.load(fp)
        curr_items = {s["name"]: s for s in curr_data.get(items_key, [])}

        changes = _skill_cdc(curr_items, prev_items) if is_skills else _plugin_cdc(curr_items, prev_items)
        version_date = curr_data.get("ingestion_date", "")
        cli_version = curr_data.get("cli_version", curr_ver)
        channel = curr_data.get("channel", "stable")

        if changes:
            cdc_path = data_dir / f"cdc_v{prev_ver}_v{curr_ver}.json"
            with open(cdc_path, "w") as fp:
                json.dump({
                    "detected_date": version_date,
                    "from_version": prev_ver,
                    "to_version": curr_ver,
                    "cli_version": cli_version,
                    "channel": channel,
                    "changes": changes,
                }, fp, indent=2)

        new_items = [c for c in changes if c["action"] == "NEW"] if changes else []
        new_path = data_dir / f"{new_prefix}_v{prev_ver}_v{curr_ver}.json"
        if is_skills:
            payload = {
                "date_of": version_date,
                "from_version": prev_ver,
                "to_version": curr_ver,
                "cli_version": cli_version,
                "channel": channel,
                "new_skills": [
                    {"name": s["skill_name"], "description": curr_items.get(s["skill_name"], {}).get("description", "")}
                    for s in new_items
                ],
                "count": len(new_items),
            }
        else:
            payload = {
                "date_of": version_date,
                "from_version": prev_ver,
                "to_version": curr_ver,
                "cli_version": cli_version,
                "channel": channel,
                "new_plugins": [
                    {
                        "name": s["plugin_name"],
                        "description": curr_items.get(s["plugin_name"], {}).get("description", ""),
                        "version": curr_items.get(s["plugin_name"], {}).get("version", ""),
                        "source": curr_items.get(s["plugin_name"], {}).get("source", ""),
                    }
                    for s in new_items
                ],
                "count": len(new_items),
            }
        with open(new_path, "w") as fp:
            json.dump(payload, fp, indent=2)

        added = len(new_items)
        deleted = len([c for c in changes if c["action"] == "DELETED"]) if changes else 0
        modified = len([c for c in changes if c["action"] == "MODIFIED"]) if changes else 0
        print(f"  {prev_ver} -> {curr_ver}: +{added} -{deleted} ~{modified}")


def main():
    print("=== Stable skills ===")
    recompute(BASE, SKILL_PAT, "skills")
    print("\n=== Stable plugins ===")
    recompute(BASE / "plugins", PLUGIN_PAT, "plugins")
    print("\n=== Beta skills ===")
    recompute(BASE / "beta", SKILL_PAT, "skills")
    print("\n=== Beta plugins ===")
    recompute(BASE / "plugins" / "beta", PLUGIN_PAT, "plugins")
    print("\nDone!")


if __name__ == "__main__":
    main()
