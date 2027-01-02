<script setup>
import { computed, ref } from 'vue'
import { t } from '../lib/i18n.js'

const props = defineProps({ grade: { type: Number, required: true } })
const baskets = {
  1: [{ pencil: 5, rubber: 2 }, { book: 50 }, { book: 30, pencil: 5 }],
  2: [{ book: 50, ruler: 20 }, { book: 50, ruler: 20, pencil: 5 }, { bag: 100 }],
}
const index = ref(0)
const payment = ref([])
const basket = computed(() => baskets[props.grade][index.value])
const sum = (values) => values.reduce((total, value) => total + value, 0)
const price = computed(() => sum(Object.values(basket.value)))
const paid = computed(() => sum(payment.value))
const result = computed(() => paid.value === price.value ? 'exact' : paid.value < price.value ? 'short' : 'over')

function next() {
  payment.value = []
  index.value = (index.value + 1) % baskets[props.grade].length
}
</script>

<template>
  <fieldset>
    <legend>{{ t('shop.title') }}</legend>
    <ul>
      <li v-for="(cost, item) in basket" :key="item">{{ t('shop.' + item, { cost }) }}</li>
    </ul>
    <div class="buttons">
      <button v-for="value in [1, 5, 10, 20, 50]" :key="value" type="button"
        :class="value === 50 ? 'note' : 'coin'" :disabled="paid >= price"
        @click="payment.push(value)">
        {{ t(value === 50 ? 'shop.note' : 'shop.coin', { value }) }}
      </button>
    </div>
    <p v-if="payment.length">{{ payment.join(' + ') }}</p>
    <p role="status">{{ t('shop.paid', { paid }) }} {{ payment.length ? t('shop.' + result) : '' }}</p>
    <div class="buttons">
      <button type="button" :disabled="!payment.length" @click="payment.pop()">{{ t('shop.undo') }}</button>
      <button type="button" :disabled="!payment.length" @click="payment = []">{{ t('shop.clear') }}</button>
      <button type="button" @click="next">{{ t('shop.next') }}</button>
    </div>
  </fieldset>
</template>

<style scoped>
fieldset { min-width: 0; border: 1px solid var(--border); border-radius: .75rem; margin: 0 0 .75rem; }
legend { font-weight: 700; }
.buttons { display: flex; flex-wrap: wrap; gap: .5rem; }
button { min-height: var(--target-size); font-size: inherit; }
.coin { border-radius: 2rem; }
.note { border-radius: .25rem; border-style: double; border-width: 3px; }
</style>
