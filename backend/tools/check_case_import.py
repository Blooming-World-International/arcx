"""Compare ARCx's CASE export with JSON returned by OpenSALT's CFPackage endpoint."""

import argparse
import json
from copy import deepcopy
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "arcx-skills-case.json"


def _index(records: list[dict], label: str) -> dict[str, dict]:
    indexed = {}
    for record in records:
        identifier = record["identifier"]
        if identifier in indexed:
            raise ValueError(f"Duplicate {label} identifier {identifier}")
        indexed[identifier] = record
    return indexed


def _normalise(package: dict) -> dict:
    result = deepcopy(package)
    for key in ("CFItems", "CFAssociations"):
        result[key] = _index(result[key], key)
    for key, records in result["CFDefinitions"].items():
        result["CFDefinitions"][key] = _index(records, key)
    return result


def compare(source: dict, returned: dict) -> dict[str, int]:
    """Compare records by UUID, allowing only observed display metadata differences."""
    expected, actual = _normalise(source), _normalise(returned)
    titles = descriptions = 0
    for identifier, link in actual["CFAssociations"].items():
        original = expected["CFAssociations"].get(identifier)
        if not original or original["associationType"] != "isChildOf":
            continue
        for key in ("originNodeURI", "destinationNodeURI"):
            title = link[key]["title"]
            if isinstance(title, str) and title.strip() and title != original[key]["title"]:
                titles += 1
                link[key]["title"] = original[key]["title"]
    for identifier, licence in actual["CFDefinitions"]["CFLicenses"].items():
        original = expected["CFDefinitions"]["CFLicenses"].get(identifier)
        if (
            original
            and "description" not in original
            and licence.get("description") == original["title"]
        ):
            del licence["description"]
            descriptions += 1
    if expected != actual:
        changed = sorted(
            k for k in expected.keys() | actual.keys() if expected.get(k) != actual.get(k)
        )
        raise ValueError(f"CASE round trip differs in {', '.join(changed)}")
    return {
        "items": len(actual["CFItems"]),
        "associations": len(actual["CFAssociations"]),
        "changed_endpoint_titles": titles,
        "added_licence_descriptions": descriptions,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", nargs="+", type=Path)
    parser.add_argument("--source", type=Path, default=DEFAULT)
    args = parser.parse_args()
    try:
        source = json.loads(args.source.read_bytes())
        for path in args.responses:
            print(path, compare(source, json.loads(path.read_bytes())))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
