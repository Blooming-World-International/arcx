<script setup>
import { computed, ref } from 'vue'
import { t } from '../lib/i18n.js'

const targets = [406, 460, 604, 236, 700, 999]
const places = ['hundreds', 'tens', 'ones']
const index = ref(0)
const digits = ref([0, 0, 0])
const checked = ref(false)
const target = computed(() => targets[index.value])
const values = computed(() => digits.value.map((digit, i) => digit * 10 ** (2 - i)))
const total = computed(() => values.value.reduce((a, b) => a + b))
const feedback = computed(() => {
  const wrong = digits.value.findIndex((digit, i) => digit !== Number(String(target.value)[i]))
  return wrong === -1
    ? t('placeBoard.match', { number: target.value })
    : t('placeBoard.retry', { place: t('placeBoard.' + places[wrong]) })
})

function next() {
  index.value = (index.value + 1) % targets.length
  digits.value = [0, 0, 0]
  checked.value = false
}
</script>

<template>
  <fieldset>
    <legend>{{ t('placeBoard.title', { number: target }) }}</legend>
    <div class="columns">
      <label v-for="(place, i) in places" :key="place">
        {{ t('placeBoard.' + place) }}
        <select v-model="digits[i]" @change="checked = false">
          <option v-for="n in 10" :key="n" :value="n - 1">{{ n - 1 }}</option>
        </select>
        <span class="blocks" aria-hidden="true">
          <span v-for="n in digits[i]" :key="n" :class="place" />
        </span>
      </label>
    </div>
    <p aria-live="polite">{{ values.join(' + ') }} = {{ total }}</p>
    <div class="actions">
      <button type="button" @click="checked = true">{{ t('placeBoard.check') }}</button>
      <button type="button" @click="next">{{ t('placeBoard.next') }}</button>
    </div>
    <div role="status">{{ checked ? feedback : '' }}</div>
  </fieldset>
</template>

<style scoped>
fieldset { min-width: 0; border: 1px solid var(--border); border-radius: .75rem; margin: 0 0 .75rem; }
legend, p { font-weight: 700; }
.columns { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .4rem; }
label { display: grid; gap: .4rem; align-content: start; overflow-wrap: anywhere; }
select, button { min-height: var(--target-size); font: inherit; }
.blocks, .actions { display: flex; flex-wrap: wrap; gap: .4rem; }
.blocks { align-items: end; min-height: 30px; color: var(--brand); }
.blocks span { background: currentColor; width: 3px; height: 30px; }
.blocks .ones { height: 3px; }
.blocks .hundreds { width: 30px; }
.blocks .hundreds, .blocks .tens {
  background-image: linear-gradient(to bottom, transparent 2px, white 2px),
    linear-gradient(to right, transparent 2px, white 2px);
  background-size: 3px 3px;
}
[role="status"]:not(:empty) { margin-top: .5rem; }
</style>
