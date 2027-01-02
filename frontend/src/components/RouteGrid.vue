<script setup>
import { computed, ref, watch } from 'vue'
import { t } from '../lib/i18n.js'

const props = defineProps({ params: { type: Object, required: true } })
const square = ref(props.params.start)
const heading = ref(0)
const arrows = ['↑', '→', '↓', '←']
const controls = computed(() => [
  { turn: -1, label: t('visual.turnLeft') },
  { turn: 0, label: t('visual.goStraight') },
  { turn: 1, label: t('visual.turnRight') },
])
const status = computed(() => {
  const directions = [t('visual.up'), t('visual.right'), t('visual.down'), t('visual.left')]
  return t('visual.location', { square: square.value, direction: directions[heading.value] })
})

function reset() {
  square.value = props.params.start
  heading.value = 0
}

watch(() => props.params.start, reset)

function destination(turn) {
  const direction = (heading.value + turn + 4) % 4
  const col = (square.value - 1) % 5
  if ((direction === 1 && col === 4) || (direction === 3 && col === 0)) return null
  const next = square.value + [-5, 1, 5, -1][direction]
  return next >= 1 && next <= 25 ? { next, direction } : null
}

function move(turn) {
  const step = destination(turn)
  if (!step) return
  heading.value = step.direction
  square.value = step.next
}
</script>

<template>
  <div class="route">
    <div class="board" aria-hidden="true">
      <span v-for="n in 25" :key="n" :class="{ start: n === params.start, first: n === params.first, here: n === square }">
        {{ n }}<b v-if="n === square">{{ arrows[heading] }}</b>
      </span>
    </div>
    <p v-if="params.first">{{ t('visual.firstMove', { square: params.first }) }}</p>
    <template v-else>
      <p aria-live="polite">{{ status }}</p>
      <div class="controls">
        <button v-for="control in controls" :key="control.turn" type="button"
          :disabled="!destination(control.turn)" @click="move(control.turn)">
          {{ control.label }}
        </button>
        <button type="button" @click="reset">{{ t('visual.restartRoute') }}</button>
      </div>
    </template>
  </div>
</template>

<style scoped>
.route { width: 100%; text-align: center; }
.board {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  max-width: 17rem;
  margin: auto;
  gap: 3px;
}
.board span {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 2.2rem;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 1rem;
}
.board .start { border: 2px dashed currentColor; }
.board .first { border: 3px solid currentColor; background: var(--brand-soft); }
.board .here { background: var(--brand); color: var(--brand-text); }
.board b { font-size: 1.2rem; }
.route p { margin: 0.45rem 0; }
.controls { display: flex; justify-content: center; flex-wrap: wrap; gap: 0.35rem; }
.controls button { min-height: 44px; padding: 0.4rem; }
@media print {
  .controls, .route p { display: none; }
  .board .here { color: black; background: white; }
}
</style>
