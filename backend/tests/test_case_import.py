"""Keep release checks sensitive to changes beyond OpenSALT display metadata."""

import json
from copy import deepcopy

import pytest

from tools.check_case_import import DEFAULT, compare

SOURCE = json.loads(DEFAULT.read_bytes())


def test_round_trip_preserves_identifiers_across_reordering_and_display_changes():
    returned = deepcopy(SOURCE)
    returned["CFItems"].reverse()
    link = returned["CFAssociations"][0]
    link["originNodeURI"]["title"] = "numbers"
    licence = returned["CFDefinitions"]["CFLicenses"][0]
    licence["description"] = licence["title"]
    result = compare(SOURCE, returned)
    assert result["changed_endpoint_titles"] == result["added_licence_descriptions"] == 1
    assert returned["CFDefinitions"]["CFLicenses"][0]["description"] == licence["title"]


@pytest.mark.parametrize("key", ["CFItems", "CFAssociations"])
def test_duplicate_identifier_rejected(key):
    returned = deepcopy(SOURCE)
    returned[key].append(returned[key][0])
    with pytest.raises(ValueError, match="Duplicate"):
        compare(SOURCE, returned)


@pytest.mark.parametrize("field", ["order", "relationship", "grade", "licence", "document"])
def test_changed_semantics_rejected(field):
    returned = deepcopy(SOURCE)
    match field:
        case "order":
            returned["CFAssociations"][0]["sequenceNumber"] += 1
        case "relationship":
            returned["CFAssociations"][-1]["destinationNodeURI"]["identifier"] = "other"
        case "grade":
            returned["CFItems"][-1]["educationLevel"] = ["99"]
        case "licence":
            returned["CFDefinitions"]["CFLicenses"][0]["licenseText"] = "different"
        case "document":
            returned["CFDocument"]["version"] = "different"
    with pytest.raises(ValueError, match="differs"):
        compare(SOURCE, returned)
