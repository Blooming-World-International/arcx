<script setup>
defineProps({ size: { type: Number, required: true } })
</script>

<template>
  <svg class="pattern-lid" viewBox="0 0 48 48" aria-hidden="true">
    <circle cx="24" cy="24" :r="10 + 6 * size" fill="var(--brand-soft)" stroke="currentColor" stroke-width="2" />
    <circle cx="24" cy="24" :r="6 + 6 * size" fill="none" stroke="currentColor" />
  </svg>
</template>

<style scoped>
.pattern-lid {
  width: 100%;
  max-width: 3rem;
  vertical-align: middle;
}
</style>
