<script setup>
import { computed, ref, watch } from 'vue'
import ExactPayment from './ExactPayment.vue'
import PlaceValueBoard from './PlaceValueBoard.vue'
import ShapeBuilder from './ShapeBuilder.vue'
import rows from '../lib/mathematics.json'
import { t } from '../lib/i18n.js'

const props = defineProps({ grade: Number })
const grade = ref(props.grade || 1)
const strand = ref('1')
watch(() => props.grade, (value) => { grade.value = value || 1 })
const topics = computed(() => rows.filter((row) =>
  row.grade === grade.value && row.code.startsWith(strand.value + '.'),
))
</script>

<template>
  <details class="maths-guide">
    <summary>{{ t('mathsGuide.title') }}</summary>
    <p>{{ t('mathsGuide.source') }}</p>
    <div class="filters">
      <label>{{ t('mathsGuide.grade') }}
        <select v-model="grade">
          <option v-for="n in 3" :key="n" :value="n">{{ n }}</option>
        </select>
      </label>
      <label>{{ t('mathsGuide.strand') }}
        <select v-model="strand">
          <option v-for="n in 3" :key="n" :value="String(n)">{{ t('mathsGuide.strand' + n) }}</option>
        </select>
      </label>
    </div>
    <article v-for="row in topics" :key="row.grade + '-' + row.code">
      <h3>{{ row.code }} · {{ row.title }}</h3>
      <p>{{ row.focus }}</p>
      <p><strong>{{ t('mathsGuide.activity') }}</strong> {{ row.activity }}</p>
      <ShapeBuilder v-if="row.grade === 3 && row.code === '3.2'" />
      <PlaceValueBoard v-if="row.grade === 3 && row.code === '1.2'" />
      <ExactPayment v-if="row.code === '2.5' && row.grade <= 2" :grade="row.grade" />
      <p class="practice" v-if="Object.keys(row.skills).length">
        <strong>{{ t('mathsGuide.practice') }}</strong> {{ Object.values(row.skills).join(' · ') }}
      </p>
      <p class="practice" v-else>{{ t('mathsGuide.classroom') }}</p>
    </article>
  </details>
</template>

<style scoped>
.maths-guide { margin-top: 1rem; font-size: .9rem; }
summary { cursor: pointer; font-weight: 700; padding-block: .65rem; color: var(--brand); }
.filters { display: flex; flex-wrap: wrap; gap: .8rem; margin-bottom: 1rem; }
label { display: grid; gap: .3rem; }
select { min-height: var(--target-size); padding: .4rem; font: inherit; border-radius: .4rem; }
article { border-top: 1px solid var(--border); padding-block: .8rem; }
h3, p { margin: 0 0 .5rem; }
.practice { color: var(--muted); }
</style>
