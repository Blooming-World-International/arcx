import { mount } from '@vue/test-utils'
import { expect, it } from 'vitest'
import MathematicsGuide from './MathematicsGuide.vue'

it('builds, separates and resets two-part figures only in Grade 3 geometry', async () => {
  const guide = mount(MathematicsGuide, { props: { grade: 3 } })
  const [grade, strand] = guide.findAll('select')
  await strand.setValue('3')
  const board = guide.get('fieldset')
  const [top, bottom] = board.findAll('select')
  const [toggle, next] = board.findAll('button')
  const status = () => board.get('[role="status"]').text()
  expect(toggle.element.disabled).toBe(true)
  await top.setValue('triangle')
  await bottom.setValue('triangle')
  expect(status()).toContain('different')
  await bottom.setValue('square')
  expect(status()).toContain('Bottom')
  for (const [upper, lower] of [['triangle', 'rectangle'], ['triangle', 'square'], ['circle', 'rectangle']]) {
    await top.setValue(upper)
    await bottom.setValue(lower)
    expect(status()).toContain('pieces match')
    expect(board.findAll('.piece')).toHaveLength(2)
    await toggle.trigger('click')
    expect(board.findAll('[transform="translate(0 14)"]')).toHaveLength(2)
    await toggle.trigger('click')
    expect(toggle.text()).toBe('Separate pieces')
    await next.trigger('click')
    expect(status()).toBe('')
    expect(board.find('.piece').exists()).toBe(false)
  }
  expect(board.text()).toContain('House')
  await grade.setValue('2')
  expect(guide.find('fieldset').exists()).toBe(false)
})
