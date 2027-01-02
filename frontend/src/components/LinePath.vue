<script setup>
import { computed, ref, watch } from 'vue'
import { t } from '../lib/i18n.js'

const props = defineProps({ params: { type: Object, required: true } })
const guide = ref(true)
const strokes = ref([])
let pointer = null

const dots = computed(() => Array.from({ length: props.params.total + 1 }, (_, i) => ({
  x: 12 + i * 336 / props.params.total,
  y: i % 2 ? 98 : 50,
})))
const sections = computed(() => dots.value.slice(1).map((end, i) => {
  const start = dots.value[i]
  const curved = (props.params.curved >> i) & 1
  const command = curved ? `Q${(start.x + end.x) / 2} ${i % 2 ? 148 : 0}` : 'L'
  return {
    d: `M${start.x} ${start.y} ${command} ${end.x} ${end.y}`,
    marked: props.params.mark === curved,
    label: curved ? t('visual.pathCurve') : t('visual.pathStraight'),
  }
}))

function clear() {
  pointer = null
  strokes.value = []
}

watch([() => props.params.total, () => props.params.curved, () => props.params.mark], () => {
  clear()
  guide.value = true
})

function draw(event) {
  if (event.pointerId !== pointer) return
  const box = event.currentTarget.getBoundingClientRect()
  if (!box.width || !box.height) return
  const x = Math.round((event.clientX - box.left) * 360 / box.width)
  const y = Math.round((event.clientY - box.top) * 148 / box.height)
  strokes.value[strokes.value.length - 1] += ` ${x},${y}`
}

function start(event) {
  if (pointer !== null || event.button !== 0) return
  event.currentTarget.setPointerCapture(event.pointerId)
  pointer = event.pointerId
  strokes.value.push('')
  draw(event)
}

function stop(event) {
  if (event.pointerId === pointer) pointer = null
}
</script>

<template>
  <div class="path-board">
    <svg
      viewBox="0 0 360 148"
      role="img"
      :aria-label="sections.map(s => s.label).join(', ')"
      @pointerdown="start"
      @pointermove="draw"
      @pointerup="stop"
      @pointercancel="stop"
      @lostpointercapture="stop"
    >
      <g :class="{ hidden: !guide }">
        <path v-for="(s, i) in sections" :key="i" :d="s.d" :class="{ marked: s.marked }" />
      </g>
      <polyline v-for="(points, i) in strokes" :key="i" :points="points" />
      <circle v-for="(dot, i) in dots" :key="i" :cx="dot.x" :cy="dot.y" r="5" />
    </svg>
    <div class="controls">
      <button type="button" @click="guide = !guide">
        {{ guide ? t('visual.hidePath') : t('visual.showPath') }}
      </button>
      <button type="button" :disabled="!strokes.length" @click="clear">
        {{ t('visual.clearPath') }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.path-board { width: min(100%, 32rem); }
svg { display: block; width: 100%; touch-action: none; cursor: crosshair; }
path, polyline { fill: none; stroke: currentColor; stroke-width: 2.5; stroke-linecap: round; }
.marked { stroke-width: 7; }
polyline { stroke: var(--brand); stroke-width: 4; stroke-linejoin: round; }
circle { fill: currentColor; stroke: var(--surface); stroke-width: 1; }
.controls { display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem; }
.controls button { min-height: 44px; }
.hidden { display: none; }
@media print {
  .hidden { display: inline; }
  .controls, polyline { display: none; }
}
</style>
