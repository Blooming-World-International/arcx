"""Guard grade-specific limits and the mapping used by the offline teacher guide."""

import json
import random
from pathlib import Path

from services.assessment import BANK
from services.problems import generate_problem
from services.skill_map import load_skill_map
from tools.case import package

ROOT = Path(__file__).resolve().parents[2]
SKILLS = load_skill_map()


def test_all_mathematics_topics_and_practice_links():
    rows = json.loads((ROOT / "frontend/src/lib/mathematics.json").read_text())
    expected = [
        (grade, f"{strand}.{part}")
        for grade in (1, 2, 3)
        for strand, size in [(1, 4 if grade == 1 else 7), (2, 5), (3, 2)]
        for part in range(1, size + 1)
    ]
    assert [(row["grade"], row["code"]) for row in rows] == expected
    guide = (ROOT / "docs/CURRICULUM.md").read_text()
    mapped = []
    for row in rows:
        assert row["title"] and row["focus"] and row["activity"]
        assert row["skills"], (row["grade"], row["code"])
        grade_section = guide.split(f"### Grade {row['grade']}\n")[1].split("\n##")[0]
        names = ", ".join(row["skills"].values()) or "—"
        assert f"| {row['code']} {row['title']} | {row['focus']} | {names} |" in grade_section
        for sid, label in row["skills"].items():
            skill = SKILLS.get(sid)
            assert (skill.grade, skill.name) == (row["grade"], label)
            mapped.append(sid)
    assert sorted(mapped) == sorted(skill.id for skill in SKILLS)


def test_grade_progression_for_counting_and_time():
    rng = random.Random(24)
    for grade, forward, backward in [(1, 50, 30), (2, 100, 50)]:
        skill = SKILLS.get(f"count-to-{forward}")
        assert skill.grade == grade
        for _ in range(500):
            p = generate_problem(skill, rng)
            if p.kind == "number-after":
                assert p.answer <= forward
            else:
                assert p.kind == "number-before" and p.operands[0] <= backward
    assert SKILLS.get("tell-time-hour").grade == 2
    assert SKILLS.get("tell-time-hour-half").grade == 3
    for _ in range(100):
        assert generate_problem(SKILLS.get("tell-time-hour"), rng).operands[1] == 0


def test_assessment_range_and_exchange_limits():
    assert BANK.version >= 2
    for grade, limit in [(1, 50), (2, 100), (3, 1000)]:
        for item in BANK.grades[grade]:
            for n in (*item.values, *item.choices, item.answer):
                assert n is None or 0 <= n <= limit
            if item.subtask not in ("addition", "subtraction"):
                continue
            a, b = item.values
            if grade == 1 and a >= 10:
                assert b < 10
                assert a % 10 + b < 10 if item.subtask == "addition" else a % 10 >= b
            if grade == 3:
                assert a >= 100
                # Count carries, reversing subtraction into an addition first.
                x = a if item.subtask == "addition" else item.answer
                assert sum(x % n + b % n >= n for n in (10, 100, 1000)) <= 1


def test_committed_case_matches_practice_graph():
    saved = json.loads((ROOT / "backend/arcx-skills-case.json").read_text())
    generated = package(SKILLS, saved["CFDocument"]["lastChangeDateTime"])
    for key in ("CFItems", "CFAssociations"):
        assert saved[key] == generated[key]
