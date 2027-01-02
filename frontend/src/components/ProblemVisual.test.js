import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import { pickThing } from '../lib/counting.js'
import ProblemVisual from './ProblemVisual.vue'

const SEED = 'problem-1'
const thing = pickThing(SEED)
const show = (type, params) => mount(ProblemVisual, { props: { visual: { type, params }, seed: SEED } })
const badges = (w) => w.findAll('.count-badge').map((b) => b.text())

describe('counting with emoji', () => {
  it('shows one emoji per thing, and names them for screen readers', () => {
    const w = show('objects', { count: 7 })
    const things = w.findAll('button.thing')
    expect(things).toHaveLength(7)
    expect(things[0].text()).toContain(thing.emoji)
    expect(w.find('figure').attributes('aria-label')).toBe(
      `7 ${thing.many}. Tap each one to count it.`,
    )
  })

  it('numbers each thing as it is tapped, and un-counts on a second tap', async () => {
    const w = show('objects', { count: 5 })
    const things = w.findAll('button.thing')
    for (const i of [0, 3, 1]) await things[i].trigger('click')
    expect(badges(w)).toEqual(['1', '3', '2']) // badges in screen order
    expect(things[3].attributes('aria-label')).toBe(`${thing.one}, number 2`)

    await things[3].trigger('click')
    expect(badges(w)).toEqual(['1', '2'])
    expect(things[3].attributes('aria-pressed')).toBe('false')
  })

  it('counts on across two groups', async () => {
    const w = show('objects', { first: 2, second: 3 })
    expect(w.findAll('.things')).toHaveLength(2)
    for (const b of w.findAll('button.thing')) await b.trigger('click')
    expect(badges(w)).toEqual(['1', '2', '3', '4', '5'])
  })
})

describe('take-away pictures', () => {
  it('crosses out the things taken away, which cannot be tapped', () => {
    const w = show('objects', { count: 7, take: 3 })
    expect(w.findAll('button.thing')).toHaveLength(4)
    expect(w.findAll('.thing.taken')).toHaveLength(3)
    expect(w.find('figure').attributes('aria-label')).toContain(`7 ${thing.many}, 3 crossed out`)
  })

  it('crosses out the last dots on ten-frames', () => {
    const w = show('ten-frame', { filled: 13, size: 10, take: 5 })
    expect(w.findAll('.frame')).toHaveLength(2)
    expect(w.findAll('.dot.first')).toHaveLength(8)
    expect(w.findAll('.dot.taken')).toHaveLength(5)
  })

  it('crosses out tens and ones taken away', () => {
    const w = show('base-ten', { tens: 5, ones: 8, take_tens: 2, take_ones: 3 })
    expect(w.findAll('.rod.taken')).toHaveLength(2)
    expect(w.findAll('.cube.taken')).toHaveLength(3)
    expect(w.find('figure').attributes('aria-label')).toBe(
      '5 tens and 8 ones. Take away 2 tens and 3 ones',
    )
  })

  it("doesn't cross out ones when there aren't enough (a ten must be broken first)", () => {
    const w = show('base-ten', { tens: 5, ones: 2, take_tens: 1, take_ones: 7 })
    expect(w.findAll('.rod.taken')).toHaveLength(1)
    expect(w.findAll('.cube.taken')).toHaveLength(0)
  })
})

describe('other pictures', () => {
  it('never shows the number in the blank box of a number line', () => {
    const w = show('number-line', { start: 5, end: 8, blank: 9 })
    const items = w.findAll('li')
    expect(items.map((li) => li.text())).toEqual(['5', '6', '7', '8', '?'])
  })

  it('uses "ten" and "one" for a single ten or one', () => {
    const w = show('base-ten', { tens: 1, ones: 1 })
    expect(w.find('figure').attributes('aria-label')).toBe('1 ten and 1 one')
  })
})

describe('coins', () => {
  it('draws each coin with its value, and says them for screen readers', () => {
    const w = show('coins', { coins: [10, 5, 1, 1] })
    const coins = w.findAll('.coin')
    expect(coins.map((c) => c.find('.coin-value').text())).toEqual(['10', '5', '1', '1'])
    expect(coins[0].classes()).toContain('ksh-10')
    expect(w.find('figure').attributes('role')).toBe('img')
    expect(w.find('figure').attributes('aria-label')).toBe(
      'Money: 10 shilling coin, 5 shilling coin, 1 shilling coin, 1 shilling coin',
    )
  })

  it('draws KSh 50 as a note', () => {
    const w = show('coins', { coins: [50, 20] })
    expect(w.find('.ksh-50').classes()).toContain('note')
    expect(w.find('.ksh-20').classes()).toContain('coin')
    expect(w.find('figure').attributes('aria-label')).toBe(
      'Money: 50 shilling note, 20 shilling coin',
    )
  })
})

describe('counting up', () => {
  it('shows the stops but not the size of the jumps', () => {
    const w = show('jumps', { stops: [37, 40, 100] })
    expect(w.findAll('.stop').map((s) => s.text())).toEqual(['KSh 37', 'KSh 40', 'KSh 100'])
    expect(w.findAll('.jump').map((j) => j.find('.question').text())).toEqual(['+?', '+?'])
    expect(w.text()).not.toContain('63')
    expect(w.find('figure').attributes('aria-label')).toBe(
      'Count up from 37 shillings to 40 shillings, then to 100 shillings. How big is each jump?',
    )
  })

  it("shows times when the stops are o'clock", () => {
    const w = show('jumps', { stops: [8, 12, 1], oclock: 1 })
    expect(w.findAll('.stop').map((s) => s.text())).toEqual(["8 o'clock", "12 o'clock", "1 o'clock"])
    expect(w.find('figure').attributes('aria-label')).toBe(
      "Count up from 8 o'clock to 12 o'clock, then to 1 o'clock. How big is each jump?",
    )
  })
})

describe('clock', () => {
  const handAngle = (w, cls) => {
    const line = w.find(`.hand.${cls}`)
    const [x, y] = ['x2', 'y2'].map((a) => Number(line.attributes(a)) - 100)
    return (Math.round((Math.atan2(x, -y) * 180) / Math.PI) + 360) % 360
  }

  it("points the hands for an o'clock time", () => {
    const w = show('clock', { hour: 3, minute: 0 })
    expect(handAngle(w, 'hour')).toBe(90)
    expect(handAngle(w, 'minute')).toBe(0)
    expect(w.findAll('.number').map((n) => n.text())).toHaveLength(12)
  })

  it('puts the hour hand three quarters of the way at quarter to', () => {
    const w = show('clock', { hour: 3, minute: 45 })
    expect(handAngle(w, 'hour')).toBe(113) // 3 hours and 45 minutes: 112.5 degrees
    expect(handAngle(w, 'minute')).toBe(270)
  })

  it('puts the hour hand halfway to the next hour at half past', () => {
    const w = show('clock', { hour: 4, minute: 30 })
    expect(handAngle(w, 'hour')).toBe(135)
    expect(handAngle(w, 'minute')).toBe(180)
  })

  it('describes where the hands point, never the time itself', () => {
    const label = (params) => show('clock', params).find('figure').attributes('aria-label')
    expect(label({ hour: 7, minute: 0 })).toBe(
      'A clock. The short hand points to 7. The long hand points to 12.',
    )
    expect(label({ hour: 12, minute: 30 })).toBe(
      'A clock. The short hand is between 12 and 1. The long hand points to 6.',
    )
    expect(label({ hour: 3, minute: 45 })).toBe(
      'A clock. The short hand is between 3 and 4. The long hand points to 9.',
    )
    expect(label({ hour: 4, minute: 30 })).not.toMatch(/half past|o'clock|quarter/)
  })
})

describe('week', () => {
  it('shows the days in order, marks the day asked about and hides the answer', () => {
    const w = show('week', { day: 1, blank: 2 })
    const days = w.findAll('.week li')
    expect(days.map((d) => d.text())).toEqual(['Mon', 'Tue', '?', 'Thu', 'Fri', 'Sat', 'Sun'])
    expect(days[1].classes()).toContain('marked')
    expect(w.text()).not.toContain('Wed')
    expect(w.find('figure').attributes('aria-label')).toBe(
      'The days of the week in order, with Tuesday marked and one day left empty',
    )
  })
})

describe('shape', () => {
  it('draws the shape turned, without naming it', () => {
    const w = show('shape', { shape: 1, turn: 0 })
    expect(w.find('polygon').attributes('points')).toBe('0,-54 62,54 -62,54')
    expect(w.find('figure').attributes('aria-label')).toBe('A shape')
    const turned = show('shape', { shape: 1, turn: 12 }) // half a turn: pointing down
    expect(turned.find('polygon').attributes('points')).toBe('0,54 -62,-54 62,-54')
  })

  it('puts a dot on each corner for the hint, and a circle has none', () => {
    expect(show('shape', { shape: 2, turn: 3, corners: 1 }).findAll('.corner')).toHaveLength(4)
    const round = show('shape', { shape: 0, turn: 0, corners: 1 })
    expect(round.findAll('.corner')).toHaveLength(0)
    expect(round.find('figure').attributes('aria-label')).toBe('A shape. It has no corners.')
  })

  it('draws a pentagon and a hexagon with a dot on each corner', () => {
    expect(show('shape', { shape: 4, turn: 0, corners: 1 }).findAll('.corner')).toHaveLength(5)
    expect(show('shape', { shape: 5, turn: 7, corners: 1 }).findAll('.corner')).toHaveLength(6)
  })
})

describe('objects shared into equal groups', () => {
  it('deals the things into equal groups, with no plus sign, and never says how many in each', () => {
    const w = show('objects', { total: 12, parts: 4 })
    const groups = w.findAll('.things.share')
    expect(groups.map((g) => g.findAll('.thing').length)).toEqual([3, 3, 3, 3])
    expect(w.find('.plus').exists()).toBe(false)
    const label = w.find('figure').attributes('aria-label')
    expect(label).toContain('shared into 4 equal groups')
    expect(label).not.toMatch(/\b3\b/)
  })
})

describe('cut-shape', () => {
  it('cuts through the middle for equal parts, and off to one side for unequal ones', () => {
    const halves = show('cut-shape', { shape: 2, parts: 2, equal: 1 })
    expect(halves.findAll('line')).toHaveLength(1)
    expect(halves.find('line').attributes('x1')).toBe('0')
    const unequal = show('cut-shape', { shape: 2, parts: 2, equal: 0 })
    expect(unequal.find('line').attributes('x1')).not.toBe('0')
    expect(show('cut-shape', { shape: 0, parts: 4, equal: 1 }).findAll('line')).toHaveLength(2)
  })

  it('numbers each part for the hint, and never says whether the parts are equal', () => {
    const w = show('cut-shape', { shape: 3, parts: 4, equal: 0, numbers: 1 })
    expect(w.findAll('text').map((t) => t.text())).toEqual(['1', '2', '3', '4'])
    const label = w.find('figure').attributes('aria-label')
    expect(label).toBe('A rectangle cut into 4 parts, each part numbered')
    expect(label).not.toMatch(/equal/)
  })
})

describe('lines', () => {
  it('draws straight and curved lines, and colours one kind only for the hint', () => {
    const question = show('lines', { curved: 0b0101, total: 4 })
    const paths = question.findAll('path')
    expect(paths.map((path) => path.attributes('d').includes('Q'))).toEqual([true, false, true, false])
    expect(question.findAll('.marked')).toHaveLength(0)
    expect(question.find('figure').attributes('aria-label')).toBe('4 lines, some straight and some curved')
    const hint = show('lines', { curved: 0b0101, total: 4, mark: 0 })
    expect(hint.findAll('.marked')).toHaveLength(2)
    expect(hint.find('figure').attributes('aria-label')).toContain('the straight ones coloured in')
  })
})

describe('pattern', () => {
  it('shows the numbers with one empty box and the jump between each', () => {
    const w = show('pattern', { terms: [700, 600, 500, 300], blank: 3, step: 100, down: 1 })
    expect(w.findAll('.box').map((b) => b.text())).toEqual(['700', '600', '500', '?', '300'])
    expect(w.findAll('.jump').map((j) => j.text())).toEqual(['−100', '−100', '−100', '−100'])
    expect(w.find('figure').attributes('aria-label')).toBe(
      'The pattern 700, 600, 500, empty box, 300. Each jump is minus 100',
    )
  })
})

describe('equal groups in multiplication and division', () => {
  it('lets a child count across rows without reading out the product', async () => {
    const w = show('objects', { rows: 3, each: 4 })
    const rows = w.findAll('.things.share')
    expect(rows.map((row) => row.findAll('button').length)).toEqual([4, 4, 4])
    expect(w.get('figure').attributes('aria-label')).toContain('3 rows with 4 in each')
    expect(w.get('figure').attributes('aria-label')).not.toContain('12')
    await rows[0].get('button').trigger('click')
    await rows[1].get('button').trigger('click')
    expect(badges(w)).toEqual(['1', '2'])
  })

  it('shows bags of a fixed size without naming the number of bags', () => {
    const w = show('objects', { total: 20, each: 5 })
    expect(w.findAll('.things.share')).toHaveLength(4)
    expect(w.findAll('.thing')).toHaveLength(20)
    expect(w.get('figure').attributes('aria-label')).toContain('20 objects packed in groups of 5')
    expect(w.find('.plus').exists()).toBe(false)
  })
})

it('aligns shorter operands and marks the exchange without solving the sum', () => {
  const w = show('columns', { a: 247, b: 36, exchange: 10, subtract: 0 })
  expect(w.findAll('td').map(cell => cell.text())).toEqual(['', '2', '4', '7', '+', '', '3', '6'])
  expect(w.find('th.marked').text()).toBe('Tens')
  expect(w.find('figure').attributes('aria-label')).toContain('247 plus 36')
})

it.each([[1, '1 m'], [2, '1 kg'], [3, '1 L']])('counts equal units of type %i once per tap', async (unit, label) => {
  const w = show('measure', { count: 5, unit })
  const buttons = w.findAll('button.unit')
  expect(buttons).toHaveLength(5)
  expect(buttons[0].text()).toBe(label)
  await buttons[4].trigger('click')
  await buttons[0].trigger('click')
  expect(badges(w)).toEqual(['2', '1'])
  await buttons[4].trigger('click')
  expect(badges(w)).toEqual(['1'])
})

it.each([1, 2, 3])('counts comparison rows independently for topic %i', async (topic) => {
  const w = show('comparison', { first: 2, second: 5, topic })
  const rows = w.findAll('.measure-row')
  expect(rows.map(r => r.findAll('button').length)).toEqual([2, 5])
  const buttons = w.findAll('button')
  expect(buttons[0].attributes('aria-label')).toBe(topic === 3 ? 'Cup' : 'Block')
  for (const i of [0, 2, 1, 3]) await buttons[i].trigger('click')
  expect(badges(w)).toEqual(['1', '2', '1', '2'])
  await buttons[0].trigger('click')
  expect(badges(w)).toEqual(['1', '1', '2'])
})

it.each([[0, 1], [6, 3], [9, 9], [10, 0]])('marks %i bundles and %i loose sticks independently', async (tens, ones) => {
  const w = show('bundles', { tens, ones })
  expect(w.findAll('.stick-card rect')).toHaveLength(tens)
  expect(w.findAll('.stick-card path')).toHaveLength(tens * 10 + ones)
  expect(w.findAll('.stick-card.loose')).toHaveLength(ones)
  const card = w.get('.stick-card')
  await card.trigger('click')
  expect(w.findAll('[aria-pressed="true"]')).toHaveLength(1)
  await card.trigger('click')
  expect(w.findAll('[aria-pressed="true"]')).toHaveLength(0)
})

it.each([[5, 1], [13, 12], [20, 20]])('marks one position among %i ordered cards', (total, position) => {
  const w = show('ordinal', { total, position })
  const cards = w.findAll('.ordinal-card')
  expect(cards).toHaveLength(total)
  expect(cards.filter(card => card.text() === '★')).toEqual([cards[position - 1]])
  expect(cards[position - 1].attributes('aria-label')).toBe('Card with a star')
  const heights = cards.map(card => parseFloat(card.element.style.height))
  expect(heights.every((h, i) => !i || h > heights[i - 1])).toBe(true)
})

it('groups the lid hint without filling the next place', () => {
  const sizes = [0, 2, 0, 2, 0]
  const question = show('lids', { sizes })
  expect(question.findAll('.boundary')).toHaveLength(0)
  expect(question.get('figure').attributes('aria-label')).toContain('Small lid, Large lid')
  const hint = show('lids', { sizes, period: 2 })
  expect(hint.findAll('.boundary')).toHaveLength(2)
  expect(hint.findAll('svg')).toHaveLength(5)
  expect(hint.text()).toBe('?')
})

describe('connected line paths', () => {
  it('keeps the path identical and marks only the requested kind in hints', () => {
    const params = { total: 3, curved: 4 }
    const w = show('line-path', params)
    expect(w.findAll('circle')).toHaveLength(4)
    expect(w.findAll('path').map(p => p.attributes('d').includes('Q'))).toEqual([false, false, true])
    expect(w.findAll('.marked')).toHaveLength(0)
    for (const mark of [0, 1]) {
      const hint = show('line-path', { ...params, mark })
      expect(hint.findAll('path').map(p => p.attributes('d'))).toEqual(w.findAll('path').map(p => p.attributes('d')))
      expect(hint.findAll('.marked')).toHaveLength(mark ? 1 : 2)
    }
  })

  it('allows tracing, hiding the guide and clearing without changing the path', async () => {
    const w = show('line-path', { total: 3, curved: 4 })
    const svg = w.get('svg')
    svg.element.getBoundingClientRect = () => ({ left: 10, top: 10, width: 180, height: 74 })
    svg.element.setPointerCapture = () => {}
    const [toggle, clear] = w.findAll('button')
    expect(clear.attributes('disabled')).toBeDefined()
    await svg.trigger('pointerdown', { pointerId: 1, button: 0, clientX: 16, clientY: 35 })
    await svg.trigger('pointermove', { pointerId: 1, clientX: 72, clientY: 59 })
    await svg.trigger('pointerup', { pointerId: 1 })
    await toggle.trigger('click')
    expect(w.get('g').classes()).toContain('hidden')
    expect(w.get('polyline').attributes('points').trim()).toBe('12,50 124,98')
    await clear.trigger('click')
    expect(w.find('polyline').exists()).toBe(false)
    await toggle.trigger('click')
    expect(w.findAll('path')).toHaveLength(3)
  })
})

describe('relative directions', () => {
  it('changes heading, continues straight and resets', async () => {
    const w = show('route', { start: 18 })
    const [left, straight, right, reset] = w.findAll('button')
    expect(w.findAll('.board span')).toHaveLength(25)
    await straight.trigger('click')
    await left.trigger('click')
    await right.trigger('click')
    expect(w.get('.here').text()).toBe('7↑')
    await right.trigger('click')
    await straight.trigger('click')
    expect(w.get('.here').text()).toBe('9→')
    await reset.trigger('click')
    expect(w.get('.here').text()).toBe('18↑')
  })

  it('blocks movement off the grid without wrapping rows', () => {
    const w = show('route', { start: 6 })
    expect(w.findAll('button')[0].attributes('disabled')).toBeDefined()
    expect(w.findAll('button')[2].attributes('disabled')).toBeUndefined()
  })

  it('shows a fixed first step in the hint', () => {
    const w = show('route', { start: 18, first: 13 })
    expect(w.get('.first').text()).toBe('13')
    expect(w.find('button').exists()).toBe(false)
  })
})
