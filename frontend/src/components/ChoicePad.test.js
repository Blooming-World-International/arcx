import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import ChoicePad from './ChoicePad.vue'

const CHOICES = ['Monday', 'Wednesday', 'Friday']

describe('ChoicePad', () => {
  it('answers with the position of the tapped word', async () => {
    const w = mount(ChoicePad, { props: { choices: CHOICES } })
    const buttons = w.findAll('button')
    expect(buttons.map((b) => b.text())).toEqual(CHOICES)
    await buttons[1].trigger('click')
    expect(w.emitted('choose')).toEqual([[1]])
  })

  it("greys out choices already tried, and they can't be tapped again", async () => {
    const w = mount(ChoicePad, { props: { choices: CHOICES, tried: [0] } })
    const first = w.findAll('button')[0]
    expect(first.classes()).toContain('tried')
    expect(first.attributes('disabled')).toBeDefined()
    await first.trigger('click')
    expect(w.emitted('choose')).toBeUndefined()
  })
})

it('pairs the three lid sizes with their answer indices', async () => {
  const w = mount(ChoicePad, { props: { choices: ['Small', 'Medium', 'Large'], lids: true } })
  const buttons = w.findAll('button')
  expect(buttons.map(b => b.get('circle').attributes('r'))).toEqual(['10', '16', '22'])
  await buttons[2].get('svg').trigger('click')
  expect(w.emitted('choose')).toEqual([[2]])
})
