<script setup>
import { computed, ref } from 'vue'
import { t } from '../lib/i18n.js'

// All pieces meet at y = 0. Reflect the top piece so a triangle points up.
const paths = {
  triangle: 'M-40 0 H40 L0 48 Z',
  circle: 'M0 0 A40 40 0 1 1 0 80 A40 40 0 1 1 0 0 Z',
  rectangle: 'M-40 0 H40 V48 H-40 Z',
  square: 'M-40 0 H40 V80 H-40 Z',
}
const figures = [
  { name: 'house', top: 'triangle', bottom: 'rectangle' },
  { name: 'tower', top: 'triangle', bottom: 'square' },
  { name: 'ball', top: 'circle', bottom: 'rectangle' },
]
const parts = ['top', 'bottom']
const index = ref(0)
const target = computed(() => figures[index.value])
const pieces = ref({})
const apart = ref(false)
const complete = computed(() => pieces.value.top && pieces.value.bottom)
const feedback = computed(() => {
  if (!complete.value) return ''
  if (pieces.value.top === pieces.value.bottom) return t('shapeBuilder.different')
  const wrong = parts.find(part => pieces.value[part] !== target.value[part])
  return wrong
    ? t('shapeBuilder.retry', { part: t('shapeBuilder.' + wrong) })
    : t('shapeBuilder.match')
})

function next() {
  index.value = (index.value + 1) % figures.length
  pieces.value = {}
  apart.value = false
}
</script>

<template>
  <fieldset>
    <legend>{{ t('shapeBuilder.title') }}</legend>
    <p>{{ t('shapeBuilder.task') }}</p>
    <strong>{{ t('shapeBuilder.' + target.name) }}</strong>
    <svg viewBox="-55 -100 110 200" aria-hidden="true">
      <g v-for="part in parts" :key="part" :transform="part === 'top' ? 'scale(1 -1)' : ''">
        <g :transform="apart ? 'translate(0 14)' : ''">
          <path v-if="pieces[part]" :d="paths[pieces[part]]" class="piece" />
          <path :d="paths[target[part]]" class="outline" />
        </g>
      </g>
    </svg>
    <div class="controls">
      <label v-for="part in parts" :key="part">
        {{ t('shapeBuilder.' + part) }}
        <select v-model="pieces[part]">
          <option disabled :value="undefined">{{ t('shapeBuilder.choose') }}</option>
          <option v-for="shape in Object.keys(paths)" :key="shape" :value="shape">
            {{ t('shapeBuilder.' + shape) }}
          </option>
        </select>
      </label>
    </div>
    <p role="status">{{ feedback }}</p>
    <div class="controls">
      <button type="button" :disabled="!complete" @click="apart = !apart">
        {{ t(apart ? 'shapeBuilder.join' : 'shapeBuilder.separate') }}
      </button>
      <button type="button" @click="next">{{ t('shapeBuilder.next') }}</button>
    </div>
  </fieldset>
</template>

<style scoped>
fieldset { min-width: 0; border: 1px solid var(--border); border-radius: .75rem; margin: 0 0 .75rem; }
legend { font-weight: 700; }
svg { display: block; height: 12rem; margin: auto; }
.piece { fill: var(--brand); fill-opacity: .3; stroke: var(--brand); stroke-width: 2; }
.outline { fill: none; stroke: currentColor; stroke-dasharray: 4 3; stroke-width: 1.5; }
.controls { display: flex; gap: .6rem; flex-wrap: wrap; }
label { display: grid; gap: .25rem; flex: 1; }
button, select { min-height: var(--target-size); font: inherit; }
</style>
