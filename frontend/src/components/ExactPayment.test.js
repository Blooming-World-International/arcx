import { mount } from '@vue/test-utils'
import { expect, it } from 'vitest'
import MathematicsGuide from './MathematicsGuide.vue'

async function shop() {
  const guide = mount(MathematicsGuide, { props: { grade: 1 } })
  const [grade, strand] = guide.findAll('select')
  expect(guide.find('fieldset').exists()).toBe(false)
  await strand.setValue('2')
  const tap = (label) => guide.findAll('button').find(b => b.text() === label).trigger('click')
  const status = () => guide.get('[role="status"]').text()
  return { guide, grade, tap, status }
}

it('checks exact payment, allows corrections and accepts different ways to pay', async () => {
  const { tap, status } = await shop()
  await tap('KSh 5 coin')
  expect(status()).toContain('Add more')
  await tap('KSh 10 coin')
  expect(status()).toContain('Too much')
  await tap('Undo')
  await tap('KSh 1 coin')
  await tap('KSh 1 coin')
  expect(status()).toContain('Paid KSh 7. Exact payment')
  await tap('Next basket')
  expect(status()).toBe('Paid KSh 0.')
  await tap('KSh 50 note')
  expect(status()).toContain('Exact payment')
  await tap('Clear payment')
  await tap('KSh 20 coin')
  await tap('KSh 20 coin')
  await tap('KSh 10 coin')
  expect(status()).toContain('Exact payment')
})

it('resets between grades and supports three items and KSh 100 in Grade 2', async () => {
  const { guide, grade, tap, status } = await shop()
  await tap('KSh 5 coin')
  await grade.setValue('2')
  expect(status()).toBe('Paid KSh 0.')
  await tap('Next basket')
  expect(guide.findAll('fieldset li')).toHaveLength(3)
  for (const label of ['KSh 50 note', 'KSh 20 coin', 'KSh 5 coin']) await tap(label)
  expect(status()).toContain('Paid KSh 75. Exact payment')
  await tap('Next basket')
  await tap('KSh 50 note')
  await tap('KSh 50 note')
  expect(status()).toContain('Paid KSh 100. Exact payment')
  await grade.setValue('3')
  expect(guide.find('fieldset').exists()).toBe(false)
})
