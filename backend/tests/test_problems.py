"""Tests for the problem generators.

Each generator makes thousands of problems, and every one is checked:
the answer is right, the numbers stay inside the skill's range from the YAML,
and the problem really practises that skill.
"""

import random

import pytest

import services.problems as problems
from services.problems import (
    DAYS,
    SHAPE_CLUES,
    SHAPES,
    Problem,
    generate_problem,
    has_generator,
    skills_without_generators,
)
from services.skill_map import load_skill_map

SKILL_MAP = load_skill_map()
RUNS = 2000


def _many(skill_id: str, runs: int = RUNS) -> list[Problem]:
    skill = SKILL_MAP.get(skill_id)
    rng = random.Random(42)
    return [generate_problem(skill, rng) for _ in range(runs)]


def _expected_answer(p: Problem) -> int:
    """Recalculate the answer independently from the problem's kind and numbers."""
    match p.kind:
        case "add" | "column-add":
            return sum(p.operands)
        case "subtract" | "column-subtract":
            a, b = p.operands
            return a - b
        case "missing-addend":
            a, target = p.operands
            return target - a
        case "compare-measures":
            a, b, _, direction = p.operands
            return sorted((a, b))[direction - 1]
        case "count" | "measure-units":
            return p.operands[0]
        case "number-after":
            return p.operands[0] + 1
        case "number-before":
            return p.operands[0] - 1
        case "count-tens":
            return p.operands[0] // 10
        case "count-ones":
            return p.operands[0] % 10
        case "lid-pattern":
            return p.operands[-(len(p.operands) // 2)]
        case "route":
            square, *moves = p.operands
            step = -5
            for move in moves:
                if move:
                    step = {-5: 1, 1: 5, 5: -1, -1: -5}[step] * (1 if move == 2 else -1)
                if abs(step) == 1:
                    assert (square - 1) // 5 == (square + step - 1) // 5
                square += step
                assert 1 <= square <= 25
            return square
        case "ordinal":
            return p.operands[1]
        case "compose-number" | "match-bundles":
            tens, ones = p.operands
            return tens * 10 + ones
        case "count-money":
            return sum(p.operands)
        case "change":
            price, paid = p.operands
            return paid - price
        case "name-shape" | "shape-riddle":
            return p.choices.index(SHAPES[p.operands[0]])
        case "line-path" | "count-lines":
            curved, total, ask = p.operands
            assert 0 < curved < 1 << total, p
            bent = bin(curved).count("1")
            return bent if ask else total - bent
        case "pattern":
            start, step, down, blank = p.operands
            return start - blank * step if down else start + blank * step
        case "name-parts":
            _, parts, equal = p.operands
            return {(2, 1): 0, (4, 1): 1}.get((parts, equal), 2)
        case "multiply":
            a, b = p.operands
            return a * b
        case "divide" | "group":
            a, b = p.operands
            assert a % b == 0
            return a // b
        case "fraction-of":
            total, parts = p.operands
            assert total % parts == 0, p
            return total // parts
        case "count-sides":
            return {"circle": 0, "triangle": 3, "pentagon": 5, "hexagon": 6}.get(
                SHAPES[p.operands[0]], 4
            )
        case "day-after" | "day-before":
            step = 1 if p.kind == "day-after" else -1
            return p.choices.index(DAYS[(p.operands[0] + step) % 7])
        case "duration-hours":
            start, end = p.operands
            return (end - start) % 12
        case "read-clock":
            hour, minute = p.operands
            return hour % 12 + 1 if minute == 45 else hour
    raise AssertionError(f"unknown kind {p.kind!r}")


# --- Every shipped skill --------------------------------------------------------


def test_every_shipped_skill_has_a_generator():
    assert skills_without_generators(SKILL_MAP) == []


@pytest.mark.parametrize("skill", list(SKILL_MAP), ids=lambda s: s.id)
def test_answers_are_correct_and_in_range(skill):
    lo, hi = skill.numbers.min, skill.numbers.max
    for p in _many(skill.id):
        assert p.skill_id == skill.id
        assert p.answer == _expected_answer(p), p
        for n in (*p.operands, p.answer):
            assert lo <= n <= hi, f"{p} has {n} outside {lo}-{hi}"
        assert p.question.strip()


@pytest.mark.parametrize("skill", list(SKILL_MAP), ids=lambda s: s.id)
def test_problems_vary(skill):
    distinct = {(p.question, p.operands) for p in _many(skill.id, runs=200)}
    assert len(distinct) >= 5, f"only {len(distinct)} different problems"


@pytest.mark.parametrize("skill", list(SKILL_MAP), ids=lambda s: s.id)
def test_same_seed_gives_same_problems(skill):
    first = [generate_problem(skill, random.Random(7)) for _ in range(10)]
    second = [generate_problem(skill, random.Random(7)) for _ in range(10)]
    assert first == second


# --- Each problem really practises its skill ------------------------------------


def test_add_within_10_uses_two_positive_numbers():
    for p in _many("add-within-10"):
        assert p.kind == "add"
        assert all(n >= 1 for n in p.operands)


def test_make_10_always_targets_10():
    for p in _many("make-10"):
        a, target = p.operands
        assert target == 10 and 1 <= a <= 9


def test_add_within_20_bridges_through_10_with_single_digits():
    for p in _many("add-within-20"):
        assert all(1 <= n <= 9 for n in p.operands)
        assert p.answer > 10


def test_add_tens_only_uses_whole_tens():
    for p in _many("add-tens"):
        assert all(n % 10 == 0 and n >= 10 for n in p.operands)


def test_no_regrouping_means_ones_add_to_9_or_less():
    for p in _many("add-within-100-no-regrouping"):
        a, b = p.operands
        assert 10 <= a <= 99 and 10 <= b <= 99
        assert a % 10 + b % 10 <= 9
        assert not (a % 10 == 0 and b % 10 == 0), "that's the add-tens skill"


def test_with_regrouping_means_ones_add_to_10_or_more():
    for p in _many("add-within-100-with-regrouping"):
        a, b = p.operands
        assert 10 <= a <= 99 and 10 <= b <= 99
        assert a % 10 + b % 10 >= 10


def test_count_coins_uses_kenyan_coins_and_more_than_ones():
    for p in _many("count-coins"):
        assert set(p.operands) <= {1, 5, 10}
        assert len(p.operands) >= 2
        assert max(p.operands) >= 5, "only KSh 1 coins would be plain counting"


def test_count_money_to_100_needs_a_twenty_or_fifty_and_more_than_20():
    for p in _many("count-money-to-100"):
        assert set(p.operands) <= {1, 5, 10, 20, 50}
        assert max(p.operands) >= 20 and len(p.operands) >= 2
        assert 20 < p.answer <= 100


def test_give_change_pays_with_one_coin_or_note_for_a_real_price():
    problems = _many("give-change")
    assert {p.operands[1] for p in problems} == {20, 50, 100, 200, 500, 1000}
    for p in problems:
        price, paid = p.operands
        assert paid / 2 < price < paid
        if paid > 100:
            assert price % 10 == 0 and price % 100
        else:
            assert price % 10
        assert f"KSh {price}" in p.question and f"KSh {paid}" in p.question


def test_clock_times_are_on_the_hour_or_half_hour():
    seen = set()
    for p in _many("tell-time-hour-half"):
        hour, minute = p.operands
        assert 1 <= hour <= 12 and minute in (0, 30)
        assert ("o'clock" in p.question) == (minute == 0)
        seen.add(minute)
    assert seen == {0, 30}


def test_quarter_hours_name_the_right_hour():
    seen = set()
    for p in _many("tell-time-quarters"):
        hour, minute = p.operands
        assert minute in (15, 45)
        if minute == 15:
            assert "quarter past" in p.question and p.answer == hour
        else:  # 3:45 is quarter to 4, and 12:45 is quarter to 1
            assert "quarter to" in p.question and p.answer == hour % 12 + 1
        seen.add(minute)
    assert seen == {15, 45}


def test_durations_are_whole_hours_and_some_go_past_12():
    past_12 = 0
    for p in _many("time-durations"):
        start, end = p.operands
        assert 1 <= p.answer <= 8 and f"at {start} o'clock" in p.question
        past_12 += end < start
    assert past_12 > 0, "going past 12 o'clock is the hard part, so it must come up"


def test_days_offer_three_different_days_each_showing_a_mistake():
    for p in _many("days-of-week"):
        day = p.operands[0]
        step = 1 if p.kind == "day-after" else -1
        assert len(set(p.choices)) == 3
        assert DAYS[(day - step) % 7] in p.choices, "the before/after mix-up should be a choice"
        # The third: the day in the question, or one day too far.
        assert {DAYS[day], DAYS[(day + 2 * step) % 7]} & set(p.choices)


def test_shapes_are_often_turned_and_squares_sit_with_rectangles():
    turned = 0
    for p in _many("name-shapes"):
        shape, turn = p.operands
        assert len(set(p.choices)) == 3 and SHAPES[shape] in p.choices
        if SHAPES[shape] in ("square", "rectangle"):
            assert {"square", "rectangle"} <= set(p.choices), "the usual mix-up must be a choice"
        if shape == 0:
            assert turn == 0, "a turned circle looks the same"
        turned += turn > 0
    assert turned > RUNS // 3, "a shape is still that shape when it's turned"


def test_counting_sides_and_corners_asks_both_and_shows_every_shape():
    problems = _many("count-sides-corners")
    assert {p.operands[0] for p in problems} == set(range(len(SHAPES)))
    assert {p.operands[2] for p in problems} == {0, 1}
    for p in problems:
        assert ("corners" in p.question) == bool(p.operands[2])


def test_shape_riddles_never_name_a_shape_and_offer_the_mix_up():
    for p in _many("describe-shapes"):
        assert not any(name in p.question for name in SHAPES), p.question
        assert p.question.startswith(SHAPE_CLUES[p.operands[0]])
        assert len(set(p.choices)) == 3
        if SHAPES[p.operands[0]] in ("pentagon", "hexagon"):
            assert {"pentagon", "hexagon"} <= set(p.choices)


def test_grade_1_names_only_the_four_grade_1_shapes():
    assert {c for p in _many("name-shapes") for c in p.choices} == set(SHAPES[:4])


def test_subtract_within_10_always_leaves_something():
    for p in _many("subtract-within-10"):
        a, b = p.operands
        assert p.kind == "subtract" and 1 <= b < a <= 10


def test_subtract_within_20_goes_back_through_10():
    for p in _many("subtract-within-20"):
        a, b = p.operands
        assert 11 <= a <= 18 and b <= 9
        assert b > a % 10, p  # more than the ones, so it crosses 10
        assert p.answer < 10


def test_subtract_tens_only_uses_whole_tens():
    for p in _many("subtract-tens"):
        assert all(n % 10 == 0 for n in p.operands) and p.answer > 0


def test_subtract_no_regrouping_has_enough_ones():
    for p in _many("subtract-within-100-no-regrouping"):
        a, b = p.operands
        assert 10 <= b < a <= 99
        assert b % 10 <= a % 10
        assert a % 10 != 0  # otherwise it's the "subtract tens" skill


def test_subtract_with_regrouping_needs_a_ten_broken():
    for p in _many("subtract-within-100-with-regrouping"):
        a, b = p.operands
        assert 10 <= b < a <= 99
        assert a % 10 < b % 10


def test_place_value_covers_all_question_types():
    kinds = {p.kind for p in _many("place-value-tens-ones", runs=200)}
    assert kinds == {"count-tens", "count-ones", "compose-number"}


def test_count_to_100_asks_before_and_after():
    kinds = {p.kind for p in _many("count-to-100", runs=200)}
    assert kinds == {"number-after", "number-before"}


# --- Registry -------------------------------------------------------------------


def test_skill_without_generator_raises():
    skill = SKILL_MAP.get("add-within-10")
    fake = type(skill)(**{**skill.__dict__, "id": "not-a-real-skill"})
    assert not has_generator("not-a-real-skill")
    with pytest.raises(KeyError, match="No problem generator for skill 'not-a-real-skill'"):
        generate_problem(fake)


def test_registering_two_generators_for_one_skill_fails():
    with pytest.raises(ValueError, match="Two generators"):
        problems.generator("add-within-10")(lambda skill, rng: None)


def test_cli_prints_samples(capsys):
    assert problems.main() == 0
    out = capsys.readouterr().out
    assert "add-within-20" in out and "answer:" in out


def test_halves_and_quarters_share_equally_and_mix_both():
    assert {p.operands[1] for p in _many("halves")} == {2}
    mixed = _many("halves-and-quarters")
    assert {p.operands[1] for p in mixed} == {2, 4}
    assert max(p.operands[0] for p in mixed) > 20, "Grade 3 goes beyond 20"
    for p in mixed:
        word = "half of" if p.operands[1] == 2 else "one quarter of"
        assert p.question == f"What is {word} {p.operands[0]}?"


def test_equal_parts_shows_every_case_and_often_unequal_cuts():
    problems = _many("equal-parts")
    cases = {p.operands for p in problems}
    assert {(s, n, e) for s in (0, 2, 3) for n in (2, 4) for e in (0, 1)} == cases
    unequal = sum(p.operands[2] == 0 for p in problems)
    assert RUNS // 5 < unequal < RUNS // 2, "unequal cuts are common, but not most"
    assert all(p.choices == ("halves", "quarters", "not equal parts") for p in problems)


def test_lines_always_mix_straight_and_curved():
    for p in _many("lines"):
        curved, total, _ = p.operands
        assert 4 <= total <= 6
        assert 0 < bin(curved).count("1") < total, "both kinds, so there is something to tell apart"


def test_patterns_show_the_numbers_with_one_missing():
    for skill_id in ("number-patterns", "number-patterns-up-and-down"):
        for p in _many(skill_id, runs=500):
            start, step, down, blank = p.operands
            terms = problems.pattern_terms(p)
            assert 1 <= blank <= 4 and min(terms) >= 0
            shown = p.question.removeprefix("What number is missing? ").split(", ")
            assert shown[blank] == "?" and [int(n) for i, n in enumerate(shown) if i != blank] == [
                n for i, n in enumerate(terms) if i != blank
            ]
    assert {p.operands[2] for p in _many("number-patterns")} == {0}, "Grade 2 counts up"
    assert {p.operands[2] for p in _many("number-patterns-up-and-down")} == {0, 1}


@pytest.mark.parametrize(
    "grade,skill", [(2, "multiply-small-tables"), (3, "multiply-single-digits")]
)
def test_multiplication_tables_and_stories(grade, skill):
    items = _many(skill, 1000)
    assert {p.operands[1] for p in items} == (
        {1, 2, 3, 4, 5, 10} if grade == 2 else set(range(1, 11))
    )
    assert all(1 <= p.operands[0] <= 9 for p in items)
    assert {problems.is_story(p) for p in items} == {True, False}


@pytest.mark.parametrize("grade,skill", [(2, "divide-within-25"), (3, "divide-two-digits")])
def test_sharing_grouping_and_exact_division(grade, skill):
    items = _many(skill, 1000)
    assert {p.kind for p in items} == {"divide", "group"}
    assert any(p.kind == "divide" and problems.is_story(p) for p in items)
    for p in items:
        total, d = p.operands
        assert total == p.answer * d
        if grade == 2:
            assert 2 <= d <= 5 and total <= (20 if d == 2 else 25)
        else:
            assert 10 <= total <= 99 and 1 <= d <= 10
            if p.kind == "group":
                assert d in (4, 5) and total <= 50


@pytest.mark.parametrize(
    "skill",
    ["multiply-small-tables", "multiply-single-digits", "divide-within-25", "divide-two-digits"],
)
def test_placement_uses_nontrivial_facts_without_stories(skill):
    rng = random.Random(7)
    for _ in range(50):
        problem = problems.placement_problem(SKILL_MAP.get(skill), rng)
        assert not problems.is_story(problem)
        assert min(*problem.operands, problem.answer) > 1
        assert problem.answer == _expected_answer(problem)


@pytest.mark.parametrize("operation", ["add", "subtract"])
@pytest.mark.parametrize("regroup", [False, True])
def test_three_digit_arithmetic(operation, regroup):
    items = _many(f"{operation}-three-digits" + ("-regroup" if regroup else ""))
    subtract = operation == "subtract"
    assert {len(str(p.operands[1])) for p in items} == ({2, 3} if subtract else {1, 2, 3})
    if regroup and not subtract:
        assert any(p.answer == 1000 for p in items)
    for p in items:
        a, b = p.operands
        assert 100 <= a <= 999 and 0 < p.answer <= 1000
        exchanges = carry = 0
        for _ in range(3):
            carry = int(a % 10 < b % 10 + carry if subtract else a % 10 + b % 10 + carry >= 10)
            exchanges += carry
            a, b = a // 10, b // 10
        assert exchanges == int(regroup)


@pytest.mark.parametrize("unit,limit", [("metre", 10), ("kilogram", 5), ("litre", 5)])
def test_measurement_stories_keep_their_units(unit, limit):
    from services.word_problems import can_write_story

    items = _many(f"calculate-{unit}s", 200)
    assert {p.kind for p in items} == {"add", "subtract"}
    assert max(p.answer for p in items) == limit
    for p in items:
        assert not can_write_story(p)
        assert p.answer == _expected_answer(p)
        assert all(1 <= n <= limit for n in (*p.operands, p.answer))
        for n in p.operands:
            assert f"{n} {unit}" + ("s" if n != 1 else "") in p.question
        assert f"1 {unit}s" not in p.question


@pytest.mark.parametrize("unit,code", [("metre", 1), ("kilogram", 2), ("litre", 3)])
def test_equal_measurement_units(unit, code):
    items = _many(f"measure-{unit}s", 100)
    assert {p.answer for p in items} == set(range(1, 6))
    for p in items:
        assert p.kind == "measure-units"
        assert p.operands == (p.answer, code)
        assert unit in p.question
        assert not p.choices


@pytest.mark.parametrize("topic,code", [("length", 1), ("mass", 2), ("capacity", 3)])
def test_informal_units_compare_both_rows_and_directions(topic, code):
    items = _many(f"compare-{topic}", 200)
    assert {(p.operands[3], p.answer == p.operands[0]) for p in items} == {
        (1, True),
        (1, False),
        (2, True),
        (2, False),
    }
    for p in items:
        a, b, unit, direction = p.operands
        assert a != b and unit == code
        assert p.answer == (min(a, b) if direction == 1 else max(a, b))
        assert ("cups" if topic == "capacity" else "blocks") in p.question


def test_matching_bundles_covers_the_full_range():
    items = _many("match-bundles", 3000)
    assert {p.answer for p in items} == set(range(1, 101))
    for p in items:
        assert p.operands == divmod(p.answer, 10)
        assert not p.choices


def test_ordinal_cards_cover_each_position_and_partial_rows():
    items = _many("ordinal-positions")
    assert {p.answer for p in items} == set(range(1, 21))
    assert {p.operands[0] for p in items} == set(range(5, 21))
    for p in items:
        total, position = p.operands
        assert 1 <= position <= total
        assert p.kind == "ordinal" and not p.choices


def test_lid_patterns_show_two_repeats_and_ask_for_each_size():
    items = _many("lid-patterns", 300)
    assert {p.answer for p in items} == {0, 1, 2}
    assert {len(p.operands) for p in items} == {4, 5, 6, 7}
    for p in items:
        assert p.choices == ("Small", "Medium", "Large")
        width = len(p.operands) // 2
        group = p.operands[:width]
        assert len(set(group)) >= 2
        assert p.operands + (p.answer,) == (group * 3)[: len(p.operands) + 1]


def test_line_paths_mix_sections_and_cover_both_questions():
    paths = _many("trace-line-paths")
    assert {p.operands[1] for p in paths} == {3, 4, 5, 6}
    assert {p.operands[2] for p in paths} == {0, 1}
    for p in paths:
        mask, total, ask = p.operands
        assert p.kind == "line-path" and 0 < mask < (1 << total) - 1
        assert p.answer == sum((mask >> i) & 1 == ask for i in range(total))


def test_routes_use_relative_turns_and_never_wrap():
    assert problems.route_squares(18, 0, 1, 2) == [18, 13, 12, 7]
    assert problems.route_squares(13, 0, 2, 0) == [13, 8, 9, 10]
    assert problems.route_squares(6, 0, 1) == []
    assert problems.route_squares(10, 0, 2) == []
    assert {p.operands[1:] for p in _many("follow-directions")} == {
        (0, turn, *end) for turn in (1, 2) for end in [(), (0,), (1,), (2,)]
    }
